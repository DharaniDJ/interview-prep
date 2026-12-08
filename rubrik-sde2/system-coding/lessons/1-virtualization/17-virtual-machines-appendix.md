# 17. Virtual machines (appendix): hypervisors, trap-and-emulate, shadow page tables, containers

**OSTEP material covered:** the appendix "A Dialogue on Virtual Machine Monitors" (`dialogue-vmm.pdf`) and "Virtual Machine Monitors" (`vmm-intro.pdf`, sections B.1 to B.6: introduction, motivation, virtualizing the CPU, virtualizing memory, the information gap, summary). The containers part is **not** in OSTEP. For it I opened the Linux man page [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html).
**Python version:** 3.12. **Level:** from zero to interview.
**Back:** [16](./16-cpu-caches-locality-false-sharing.md) | **Back to index:** [Virtualization index](./00-index.md)

---

## 1. The idea in plain words

An OS virtualizes the hardware for **processes**. A **virtual machine monitor (VMM)**, also called a **hypervisor**, virtualizes the hardware for whole **operating systems**. It sits **below** the OS. Each guest OS believes it owns the machine. It does not know.

Why use it (appendix B.2): **server consolidation** (many lightly used machines become VMs on one), running another OS on a desktop, and testing and debugging on many OS types.

The key technique is the same one used for processes: **limited direct execution**. The guest runs directly on the CPU. When it does something privileged, the hardware **traps** to the VMM. The VMM acts as if it were the hardware.

## 2. Real-life analogy

A hotel manager (VMM) and several tenants (guest OSes), each running their own small business in a rented floor. Each tenant thinks the floor is a whole building. If a tenant wants to change the main door lock (a privileged action), they call the manager, who does it in a way that does not affect the other floors.

| Analogy | Real part |
|---|---|
| Hotel manager | VMM / hypervisor |
| Tenant running a business | guest OS |
| Tenant's staff | guest user processes |
| "Call the manager to change the lock" | trap on a privileged instruction |
| Floor numbers the tenant uses vs real floors | guest physical page vs machine page |

## 3. Diagram

```
 Without a VMM:            With a VMM:

 +-----------+             +-------+ +-------+
 | processes |             | procs | | procs |
 +-----------+             +-------+ +-------+
 |    OS     |             | OS A  | | OS B  |   <- run in user mode
 +-----------+             +-------+-+-------+
 | hardware  |             |       VMM       |   <- only this is privileged
 +-----------+             +-----------------+
                           |    hardware     |
                           +-----------------+
```

```mermaid
sequenceDiagram
  participant P as Guest process
  participant HW as Hardware
  participant V as VMM
  participant G as Guest OS
  P->>HW: system call (trap)
  HW->>V: trap goes to the VMM first
  V->>G: jump to the guest OS trap handler (it registered one at boot)
  G->>HW: return-from-trap (privileged)
  HW->>V: traps to the VMM
  V->>P: VMM does the real return to the process
```

## 4. Virtualizing the CPU (appendix B.3)

- To "boot" an OS on a VMM, the VMM jumps to the OS's first instruction. After that, the OS runs directly.
- **Machine switch:** like a context switch, but the VMM saves and restores the whole machine state (including privileged state) when it moves from one OS to another.
- **The trick:** the VMM runs in **kernel (privileged) mode**. The guest OS runs in **user mode**. When the guest OS tries a privileged action, the hardware traps to the VMM. This is **trap-and-emulate**.
- **Boot:** when the guest OS installs its trap handlers, that is privileged, so it traps. The VMM **records** where the guest wants traps to go, and keeps its own handlers in the real table.
- **System call:** the process traps, the VMM gets it first, **forwards** to the guest OS handler. When the guest OS does return-from-trap (privileged), it traps again, and the VMM does the real return. So a system call costs more than on bare metal.
- **Guest privilege levels** are virtual: the VMM tracks whether the guest is "in kernel mode" or "in user mode", so the guest OS can be protected from its own processes.

## 5. Virtualizing memory (appendix B.4)

Now there are **three** kinds of address:

| Name | Meaning |
|---|---|
| Virtual | what a guest process uses |
| "Physical" | what the guest OS thinks is physical memory (a pretend layer) |
| Machine | the real memory of the host |

- The guest OS maps **virtual to "physical"** (its own page tables). The VMM maps **"physical" to machine**, with a table per VM.
- **Software-managed TLB (the book's main case):** a TLB miss traps to the **VMM** handler. The VMM jumps to the guest OS miss handler. The guest OS looks up its page table and tries to install the (virtual to "physical") mapping. That is privileged, so it traps again to the VMM. The VMM then installs its own mapping: **virtual to machine**. A TLB miss costs much more than without a VMM. The Disco system added a **VMM-level software TLB** to skip some of the steps.
- **Hardware-managed TLB (aside in the appendix):** hardware walks the page table by itself, so the VMM cannot step in on each miss. So the VMM watches the guest's page-table changes and keeps a **shadow page table** per process, which maps virtual addresses straight to machine pages. The VMM installs the shadow table when the guest OS loads its own table base register. The hardware uses the shadow table, and the guest never knows.

## 6. Paravirtualization and the information gap (appendix B.4, B.5)

- **Para-virtualization:** the guest OS is **modified** to work with the VMM (for example, it calls the VMM directly). It can be nearly as fast as running without a VMM, but it needs source changes.
- **Information gap:** the VMM does not know what the guest is doing. Two examples from the appendix:
  - The guest OS idle loop spins. The VMM would like to give that CPU time to another OS. Fix: infer that the OS entered low-power mode, or change the OS.
  - **Double zeroing:** the VMM zeroes a page before giving it to a guest OS. The guest OS zeroes it again before giving it to a process. The Disco authors changed the guest OS (IRIX) so it does not re-zero pages that the VMM zeroed.
- **VMM vs OS abstraction:** an OS gives **nicer** interfaces (processes, files). A VMM gives an interface **identical to the hardware**, not nicer.
- The appendix says hardware support for virtualization has changed things, and it does not go further into I/O or the "hosted" setup. I am not adding hardware-specific claims.

## 7. Containers vs VMs (not in OSTEP)

| | VM | Container |
|---|---|---|
| Isolation unit | whole guest OS | group of processes |
| Kernel | each VM has its own | all containers share the **host kernel** |
| How isolation works | VMM + hardware traps, separate memory maps | Linux **namespaces** (what you can see) and **cgroups** (how much you can use) [cgroups: general knowledge, I did not open a page for them] |
| Start time | slower (boots a kernel) [general knowledge, no number] | faster (starts processes) [general knowledge, no number] |
| Different OS inside | yes (Windows on a Linux host) | no (needs the same kernel) |
| Attack surface | the hypervisor | the shared kernel is a bigger surface |
| Memory overhead | a kernel per VM | small |

From the man page I opened: a **namespace** wraps a global system resource in an abstraction so that processes inside it appear to have their own isolated instance of the resource. One use of namespaces is to implement containers. The page lists types such as Cgroup, IPC, Network, Mount, PID and Time. So a container is **not** a small VM: it is processes with a restricted view.

## 8. Worked numbers

I did not find a source in this task with real cost numbers for traps or VM overhead, so these are counting examples:

| Event | Without VMM | With VMM (trap-and-emulate) |
|---|---|---|
| Normal ALU instruction | runs directly | runs directly (no cost) |
| System call | 1 trap in, 1 return | trap to VMM, forward to guest, guest return traps again: **2 extra VMM entries** |
| Guest page-table write | a plain store | traps to VMM to update the shadow table |
| Software TLB miss | 1 trap to OS handler | trap to VMM, then guest handler, then trap again for the privileged TLB write: **at least 2 extra traps** |

**Memory count.** 2 VMs each map guest "physical" page 3. The VMM maps them to two different machine pages (in the demo, machine pages 1000 and 1001). The same guest page number does not collide.

**Server consolidation (example, my numbers).** 10 servers at 10% load each could fit as 10 VMs on 2 hosts at about 50% load each. Memory and I/O limits would still need checking. These are example values, not measurements.

## 9. Runnable Python demo

Brute force: **interpret** every guest instruction in software and check each one (an emulator). That is correct but slow. The thought process: let ordinary instructions run directly, and trap only the rare privileged ones. The demo models a CPU that traps the privileged ops, a VMM that records the guest trap handler and forwards syscalls, and a shadow page table that equals the composition of the two maps. Costs: O(1) per trap. Space: one shadow table per guest process. At the end a PID-namespace toy shows the container idea. No threads are used.

```python
"""Lesson 17 demo: trap-and-emulate, shadow page tables, and a PID namespace toy.

A SIMULATION of the ideas in the OSTEP VMM appendix. No real virtualization happens.
Single-threaded.
"""


class PrivilegedInstruction(Exception):
    """The 'hardware' raises this when unprivileged code does something privileged."""


class Cpu:
    """Runs in user mode only. Any privileged op traps to the VMM."""

    def execute(self, op, vmm, vm):
        if op[0] in ("set_trap_handler", "iret", "write_page_table"):
            # The guest OS thinks it is privileged, but really it is not.
            return vmm.handle_trap(vm, op)
        if op[0] == "syscall":
            # A guest process makes a system call: a trap, goes to the VMM first.
            return vmm.handle_trap(vm, op)
        if op[0] == "add":
            return op[1] + op[2]       # ordinary instruction: runs directly on the CPU
        raise ValueError(op)


class VM:
    def __init__(self, name):
        self.name = name
        self.virtual_trap_handler = None   # where the guest OS WANTS traps to go
        self.guest_mode = "user"           # virtual privilege level: "kernel" or "user"
        self.guest_page_table = {}         # guest virtual page -> guest "physical" page
        self.shadow = {}                   # guest virtual page -> machine page (what the CPU uses)
        self.log = []


class VMM:
    """The real privileged owner. Owns the trap table and the guest-physical to machine map."""

    def __init__(self):
        self.p2m = {}   # (vm name, guest physical page) -> machine page
        self.free_machine_pages = list(range(1000, 1100))
        self.traps = 0

    def machine_page_for(self, vm, gpp):
        key = (vm.name, gpp)
        if key not in self.p2m:
            self.p2m[key] = self.free_machine_pages.pop(0)
        return self.p2m[key]

    def handle_trap(self, vm, op):
        self.traps += 1
        kind = op[0]
        if kind == "set_trap_handler":
            # Guest OS boot: record where it wants traps. Do NOT touch the real trap table.
            vm.virtual_trap_handler = op[1]
            vm.log.append("record handler")
            return "ok"
        if kind == "syscall":
            # The VMM got the trap first. Forward it to the guest OS handler.
            assert vm.virtual_trap_handler is not None
            vm.guest_mode = "kernel"
            vm.log.append("forward syscall")
            return vm.virtual_trap_handler
        if kind == "iret":
            # Guest OS returns to its user process: the real return-from-trap is the VMM's job.
            vm.guest_mode = "user"
            vm.log.append("return to guest user")
            return "returned"
        if kind == "write_page_table":
            _, gvp, gpp = op
            vm.guest_page_table[gvp] = gpp
            # Shadow page table: the CPU must see guest-virtual -> MACHINE directly.
            vm.shadow[gvp] = self.machine_page_for(vm, gpp)
            vm.log.append("update shadow")
            return "ok"
        raise ValueError(kind)


class PidNamespace:
    """Container idea: same kernel, but each namespace has its own PID numbering."""

    def __init__(self):
        self.host_to_local = {}
        self.next_local = 1

    def add(self, host_pid):
        self.host_to_local[host_pid] = self.next_local
        self.next_local += 1
        return self.host_to_local[host_pid]

    def can_see(self, host_pid):
        return host_pid in self.host_to_local


def main():
    cpu, vmm = Cpu(), VMM()
    a, b = VM("A"), VM("B")

    # ----- Boot: guest OS installs its trap handler. This traps to the VMM. -----
    assert cpu.execute(("set_trap_handler", "A_handler"), vmm, a) == "ok"
    cpu.execute(("set_trap_handler", "B_handler"), vmm, b)
    assert a.virtual_trap_handler == "A_handler" and b.virtual_trap_handler == "B_handler"
    assert vmm.traps == 2

    # ----- Normal instructions run directly: no trap, no cost -----
    assert cpu.execute(("add", 2, 3), vmm, a) == 5
    assert vmm.traps == 2

    # ----- A syscall in guest A goes to the VMM first, then to A's own handler -----
    target = cpu.execute(("syscall",), vmm, a)
    assert target == "A_handler" and a.guest_mode == "kernel"
    cpu.execute(("iret",), vmm, a)       # the guest's return-from-trap also traps
    assert a.guest_mode == "user"
    # 2 boot traps (A and B) + 1 syscall + 1 iret = 4. The add did not trap.
    assert vmm.traps == 4
    assert a.log == ["record handler", "forward syscall", "return to guest user"]

    # ----- Memory: two page-table layers, and the shadow page table that merges them -----
    # Both guests use the same guest-virtual page 7 and guest-physical page 3.
    cpu.execute(("write_page_table", 7, 3), vmm, a)
    cpu.execute(("write_page_table", 7, 3), vmm, b)
    # Each guest "physical" page 3 sits in a different machine page: isolation.
    assert a.shadow[7] != b.shadow[7]
    # Shadow = composition: guest PT then VMM map.
    for vm in (a, b):
        gpp = vm.guest_page_table[7]
        assert vm.shadow[7] == vmm.p2m[(vm.name, gpp)]
    # Changing the guest PT (a privileged write) traps and the VMM refreshes the shadow.
    before = vmm.traps
    cpu.execute(("write_page_table", 7, 9), vmm, a)
    assert vmm.traps == before + 1
    assert a.shadow[7] == vmm.p2m[("A", 9)] and a.shadow[7] != vmm.p2m[("A", 3)]
    # The cost of this design: every page-table write by the guest is a trap.

    # ----- Containers: same kernel, separate views -----
    c1, c2 = PidNamespace(), PidNamespace()
    assert c1.add(4321) == 1 and c2.add(5555) == 1  # both see their first process as PID 1
    assert c1.can_see(4321) and not c1.can_see(5555)
    # A VM would also have its own kernel. A container has none: it shares the host kernel.
    kernels = {"vm_a": 1, "vm_b": 1, "container_1": 0, "container_2": 0}
    assert sum(kernels.values()) == 2      # two extra guest kernels exist, for the two VMs only
    print("all asserts passed")


if __name__ == "__main__":
    main()
```

**Test run** (real output):

```text
all asserts passed
[exit code 0]
```

## 10. Common mistakes

- Saying a VMM and an OS do the same job. A VMM gives the raw hardware view. An OS gives nicer abstractions.
- Saying the guest OS runs in kernel mode on the real CPU. In the classic design it runs in user mode, and the VMM holds the privilege.
- Forgetting that there are **three** address levels with a VMM.
- Saying containers have their own kernel. They share the host kernel.
- Saying containers are always safer or always faster. They isolate less strongly than VMs, and they start faster.
- Treating a shadow page table as a copy that never changes. It must follow every guest page-table update.

## 11. How it shows up in the interview

**Question files:**

- [M01 OS and threading MCQs](../../example-questions/M01-os-and-threading-mcqs.md): "VM vs container" and "what is a trap" questions.
- [D02 in-memory file system](../../example-questions/D02-in-memory-file-system.md): a layered "translation table" design is the same idea as the VMM's physical-to-machine map.
- [A18 thread-safe memory allocator](../../example-questions/A18-thread-safe-memory-allocator.md): double zeroing and "who owns which layer of memory" come up when you discuss allocators under a hypervisor or under a container memory limit.

**OA-style MCQs**

1. Which component sets the real trap table in a virtualized machine?
   a) the guest OS  b) the VMM  c) the guest process  d) the BIOS only.
   **Answer: b.**
2. A guest OS tries to install its page-table base register. What happens?
   a) it works silently  b) it traps to the VMM  c) it crashes the host  d) it is ignored.
   **Answer: b.** (In the hardware-managed TLB case the VMM then installs the shadow table.)
3. Which is shared between two containers on one host?
   a) the kernel  b) the guest OS image  c) the hypervisor only  d) the page tables.
   **Answer: a.**
4. What does a shadow page table map?
   a) guest virtual to machine addresses  b) guest physical to disk  c) machine to guest  d) host virtual to guest physical.
   **Answer: a.**
5. What is para-virtualization?
   a) running without a VMM  b) a modified guest OS that cooperates with the VMM  c) nested VMs  d) a hardware cache.
   **Answer: b.**

**Likely follow-ups**

- "How does a hypervisor give each VM isolated memory?" (a per-VM guest-physical to machine map, plus shadow tables or hardware nested tables [nested tables: general knowledge].)
- "Why are containers lighter than VMs?" (no guest kernel, shared host kernel.)
- "When would you choose a VM over a container?" (a different OS, stronger isolation.)
- "How would you back up a running VM?" [GUESS: take a snapshot of its virtual disk through the hypervisor, then copy the snapshot. I did not research this, so say what you know and ask which hypervisor API is in use.]

## 12. Say it like this

> "A hypervisor sits under the guest OSes and virtualizes the hardware for them. It uses limited direct execution: the guest runs directly, and privileged instructions trap to the hypervisor, which emulates them. At boot, the guest registers its trap handlers, and the hypervisor records them. A system call goes to the hypervisor first, which forwards it to the guest. For memory there are three layers: guest virtual, guest physical and machine. The hypervisor keeps a map from guest physical to machine, and with a hardware-walked page table it keeps a shadow page table that goes straight from virtual to machine. Containers are different: they share the host kernel and use namespaces for isolation, so they are lighter but isolate less."
