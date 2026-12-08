# 13. Security: the threat model, authentication, access control

**OSTEP chapters:** 52 (A Dialogue on Security), 53 (Introduction to Operating System Security), 54 (Authentication), 55 (Access Control). The security dialogue is credited to Peter Reiher (UCLA), and the other security chapters carry his copyright line.
Sources I opened: [dialogue-security.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-security.pdf), [security-intro.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/security-intro.pdf), [security-authentication.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/security-authentication.pdf), [security-access.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/security-access.pdf).
Previous: [12-afs](12-afs.md). Next: [14-cryptography-and-distributed-security](14-cryptography-and-distributed-security.md). Index: [00-index](00-index.md).

## 1. The idea in plain words

### 1.1 Why security is not reliability

Reliability is about **accidents**: disks fail, networks drop packets. Security is about a **human adversary** who wants your data to leak, change, or become unavailable. The dialogue (ch. 52) says such an adversary is clever, persistent, flexible and sneaky, so you must protect your assets "despite anything they try".

### 1.2 The threat model

"Threat model" is a phrase **I** use. The chapters do not use it as a heading. What they give you are the parts you need to build one:

| Part | Question | From the chapters |
|---|---|---|
| Assets | What are we protecting? | Ch. 53.2: for an OS, "everything" |
| Goals | What must hold? | **Confidentiality, Integrity, Availability**, plus controlled sharing and **non-repudiation** (ch. 53.3) |
| Policy | Exactly who may do what? | A goal turned into a precise rule, e.g. "users A and B may write file X, no one else" |
| Adversary | Who attacks, with what power? | "Genuine adversaries"; attackers go for the **weakest link**, often a human user (ch. 53.5 tip) |
| Mechanism | What enforces it? | Process isolation, virtual memory, system calls, access checks |

Write a threat model as a short table: asset, who can reach it, what they could do, what stops them. In an interview, say your **assumptions** out loud ("the network is hostile; the server OS is trusted").

### 1.3 Design principles (ch. 53.4, from Saltzer and Schroeder)

| Principle | One line |
|---|---|
| Economy of mechanism | Keep it small and simple |
| Fail-safe defaults | Default to **deny** |
| Complete mediation | Check **every** access, every time |
| Open design | Assume the attacker knows your design |
| Separation of privilege | Need two things (password + device) for critical actions |
| **Least privilege** | Give the **minimum** rights needed |
| Least common mechanism | Do not share mechanisms between users (each process has its own page table) |
| Acceptability | If users will not use it, it is worthless |

### 1.4 Authentication (ch. 54)

Authentication answers: **who are you?** The OS attaches an identity to every process (a child **inherits** its parent's identity through `fork`). At login, the OS must **verify** the human before it sets that identity. The chapter lists three classic ways:

| Factor | Idea | Example | Weakness |
|---|---|---|---|
| What you **know** | A secret | Password | Guessable, leakable |
| What you **have** | An object | Phone, hardware token | Can be stolen |
| What you **are** | Body or behavior | Fingerprint | Cannot be changed if leaked [general knowledge] |

**Passwords, done right** (the chapter's reasoning, step by step):

1. The system does not need to know your password. It only needs to check that you know it.
2. So **store a hash**, not the password. At login, hash what the user typed and compare.
3. Use a widely known **cryptographic hash**. But an attacker who steals the file can hash a whole **dictionary** once and compare strings. Same hash function for everyone means one precomputed table cracks every user.
4. Fix: add a **salt**. Generate a random number (the chapter says "say 32 or 64 bits") per password, join it to the password, hash, and store the salt next to the hash. Now the attacker needs a new table **per salt**. They must hash every guess freshly for each stolen entry. Idea is from Morris and Thompson (1979).
5. Slow down guessing: lock the account or slow checks after wrong guesses.
6. Passwords alone are weak. Use **multi-factor authentication**: two or more factors together. (The chapter's example is an ATM: card + PIN.)

My additions, not from the chapter [general knowledge]: use a **deliberately slow** password hash (scrypt, bcrypt, Argon2, PBKDF2) so each guess costs time. Use a constant-time comparison. Python's `hmac.compare_digest` does that.

**Tip from the chapter, "Avoid storing secrets":** if you must store a secret, store a hash, or else encrypt it. Keep it in as few places as possible. Remember logs, backups and temp editor files. Do not embed secrets in executables you give to others.

The chapter also covers authenticating **non-humans** (programs and machines), which leans on cryptography: they prove themselves with a **key** instead of a password (see [14](14-cryptography-and-distributed-security.md)).

**Biometrics (ch. 54.6).** Every biometric reader makes two errors: it can **reject** the real user (false negative) and **accept** the wrong person (false positive). You tune the reader and trade one for the other. The chapter's point to remember: you cannot change your fingerprint if the template leaks, so biometrics fit as **one factor among several**.

### 1.5 Access control (ch. 55)

Authentication says **who**. Access control says **what that who may do**. Terms: a **principal** (the user or process), an **object** (file, device), and **rights** (read, write, execute).

Two ways to store the rules:

| | ACL (access control list) | Capability |
|---|---|---|
| Where it lives | **On the object**: "who may use me" | **With the subject**: "what I may use" |
| Analogy | Guest list at a club door | A key in your pocket |
| Check | Look up the caller on the object's list | Check the caller holds a valid key |
| "Who can open file X?" | Easy: read the list | Hard: search every holder |
| "What can user U open?" | Hard | Easy: U's capability list |
| **Revoke** | Easy: edit the list | Can be hard: copies may exist |
| Danger | Big lists cost space and time | Must be **unforgeable**; copying is easy |

The chapter's details:

- Unix kept ACLs tiny: **nine bits** per file, as three groups of read/write/execute for **owner**, **group**, **everyone else**.
- A capability is just bits, so anyone could forge or copy it. Systems fix this by keeping capabilities in **OS memory** (the process only gets a handle), or by making them **cryptographically protected** and long enough to be unguessable (it says these make most sense in distributed systems, picked up again in ch. 57).
- **Discretionary** access control: the owner decides. **Mandatory** access control: a central authority decides, and users cannot override it (the military example).
- **Role-based access control (RBAC):** users take on **roles** (Programmer, Manager) and rights attach to roles. A user may hold disjoint roles but typically drops the old role's rights when switching.
- **umask and `chmod`:** Unix file permissions are set with `chmod`, and the `umask()` call removes bits from the permissions of new files (ch. 55.6). **`sudo`** runs a command under another identity after a fresh authentication, and the chapter links it to RBAC (`sudo -u Programmer ...`).
- **setuid:** a program that runs with its owner's rights, not the caller's, so it can do one limited privileged job. The chapter warns that not all setuid programs are carefully written. Least privilege applies.

## 2. Real-life analogy

An **office building**.

- Authentication = the badge desk checks your ID photo (what you are), your badge (what you have), or the PIN you type (what you know).
- ACL = each **door** has a list of names.
- Capability = you carry a **keycard** for each door you may open. Lose it, and someone else can walk in.
- Least privilege = the cleaner's keycard opens floors 1 to 3 at night, not the server room.
- Salted hash = the front desk keeps only a scrambled version of each PIN, mixed with a random number per person, so a stolen list does not help.

| Story | Real part |
|---|---|
| Badge desk | Login and authentication |
| List at each door | ACL |
| Keycard | Capability |
| Cleaner's limited card | Least privilege |
| Scrambled PIN + random number | Salted hash |
| Card plus PIN | Two-factor authentication |

## 3. Diagram

```mermaid
flowchart LR
    U[User] -->|password + second factor| A[Authenticate]
    A -->|identity set on process| P[Process]
    P -->|open file| M[Reference monitor: check every time]
    M -->|ACL on object or capability held| D{Allowed?}
    D -->|yes| F[(File)]
    D -->|no| E[Deny, log]
```

```
password stored as:  [ salt (random, not secret) | scrypt(password, salt) ]
login:               recompute with stored salt, compare in constant time
```

## 4. The OSTEP C idea in a few lines

The chapters are light on code. The one place a C idea helps is the Unix permission bits (nine bits: owner, group, other):

```c
// mode 0640 = owner rw-, group r--, others ---
chmod("/tmp/report", 0640);          // set the 9-bit ACL
open("/tmp/report", O_RDWR);         // kernel checks the caller against owner/group/other
```

Each `open()` traps to the OS, which looks up the process identity in its process control block (PCB) and checks the object's ACL. That check on **every** call is "complete mediation".

## 5. Worked numbers

| Question | Math | Answer |
|---|---|---|
| Salt of 32 bits: how many tables must a lookup attacker precompute? | 2^32 | about 4.3 billion tables, one per salt value. Not practical. |
| Salt of 16 bytes (128 bits, what my demo uses) | 2^128 | far beyond reach |
| Unix ACL size | 3 entries x 3 bits | 9 bits per file |
| 6-digit one-time code | 10^6 values | guessing needs about 500,000 tries on average [my arithmetic]; so rate limits matter |
| Space for per-file ACLs of 5 users at 4 bytes each | 20 bytes per file | a billion files = 20 GB [my illustration] |

A salt does not make a weak password strong. It stops **precomputation** and **same-password-same-hash** matching. The chapter says the attack is "still feasible if you have chosen passwords badly".

## 6. Runnable demo: password store, TOTP-style code, ACL, capability

**Brute force.** Store passwords in plain text, and keep a global `if user == "admin"` check. One leak ends everything.

**Thought process.**

- Never store the password. Store `salt + slow_hash(password, salt)`.
- Compare with `hmac.compare_digest`, so the time taken does not hint at where the mismatch is.
- Limit guessing: after 5 wrong tries, lock the account (the chapter: stop or slow guessing). The demo asserts that even the right password is refused when locked.
- A second factor: a short code computed from a **shared secret** and the **current time window** (the HOTP/TOTP idea; the formula is from RFC 4226, which I did not open; the demo checks three codes for the public RFC test key `12345678901234567890`: 755224, 287082, 359152. These test values come from the RV-3 review note, and my run matches them. I have not opened the RFC myself).
- Access control: put an ACL on the object (easy revoke). For a ticket you carry, sign it with a key only the issuer holds (unforgeable), and bind it to **one object and one right** (least privilege).

**Better approach.** The code below does these four things. Secrets come from `secrets.token_bytes` at run time and are **never printed**. The scrypt cost here (`n=2**10`) is only to keep the demo fast. The OWASP Password Storage Cheat Sheet (opened) says: prefer Argon2id; if it is not available, use scrypt with at least N=2^17, r=8, p=1 (or a trade-off such as N=2^16, p=2); bcrypt only for old systems, work factor 10 or more; PBKDF2-HMAC-SHA256 with 600,000 iterations when FIPS is required. Fast hashes such as SHA-256 are not suitable. It also says to benchmark on your own servers and keep a hash under about one second.

**Complexity.** Password check costs one slow hash (by design). ACL lookup is O(1) per user. Capability check is one HMAC, O(size of the message).

**Thread note.** The stores are plain dicts. With several threads, guard `rows` and `acl` with one `threading.Lock` (the GIL does not make "check, then update" atomic). Ask the interviewer which classes you may use.

```python
# Lesson 13 demo: salted password hashing, a TOTP-style second factor,
# ACL vs capability, and least privilege. Secrets are generated at run time
# and never printed.
import hashlib
import hmac
import secrets
import struct


# ---- Passwords: never store the password. Store salt + slow hash. ----
class PasswordStore:
    def __init__(self):
        # user -> (salt, hash). The salt is random per user and not secret.
        self.rows = {}
        # user -> count of wrong guesses in a row. Lock after MAX_FAILS (chapter: slow or stop guessing).
        self.fails = {}
        self.MAX_FAILS = 5

    @staticmethod
    def _hash(password, salt):
        # scrypt is slow and memory-hungry on purpose. n=2**10 keeps the demo quick;
        # real systems use stronger settings. [GUESS: check current guidance]
        return hashlib.scrypt(password.encode(), salt=salt, n=2**10, r=8, p=1)

    def register(self, user, password):
        salt = secrets.token_bytes(16)
        self.rows[user] = (salt, self._hash(password, salt))

    def check(self, user, password):
        if user not in self.rows:
            return False
        if self.fails.get(user, 0) >= self.MAX_FAILS:
            # Locked: even the right password is refused until an admin resets it.
            return False
        salt, stored = self.rows[user]
        # compare_digest takes the same time for any mismatch position.
        ok = hmac.compare_digest(stored, self._hash(password, salt))
        self.fails[user] = 0 if ok else self.fails.get(user, 0) + 1
        return ok


# ---- Second factor: HOTP/TOTP idea (HMAC of a counter, cut to 6 digits) ----
def hotp(secret, counter):
    mac = hmac.new(secret, struct.pack(">Q", counter), hashlib.sha1).digest()
    offset = mac[-1] & 0x0F
    code = struct.unpack(">I", mac[offset:offset + 4])[0] & 0x7FFFFFFF
    return f"{code % 10**6:06d}"


def totp(secret, now_seconds, step=30):
    return hotp(secret, int(now_seconds // step))


# ---- Access control: ACL (list on the object) ----
class AclFileSystem:
    def __init__(self):
        self.acl = {}     # path -> {user: set of rights}
        self.data = {}

    def create(self, path, owner):
        self.acl[path] = {owner: {"read", "write"}}
        self.data[path] = b""

    def grant(self, path, user, rights):
        self.acl[path][user] = set(rights)

    def revoke(self, path, user):
        self.acl[path].pop(user, None)      # one place to look: easy revoke

    def read(self, user, path):
        # Complete mediation: check on EVERY call.
        if "read" not in self.acl[path].get(user, set()):
            raise PermissionError(f"{user} cannot read {path}")
        return self.data[path]


# ---- Access control: capability (a signed ticket the holder carries) ----
class CapabilityIssuer:
    def __init__(self):
        # Only the issuer knows this key, so users cannot forge tickets.
        self._key = secrets.token_bytes(32)

    def issue(self, path, right):
        msg = f"{path}|{right}".encode()
        return msg, hmac.new(self._key, msg, hashlib.sha256).digest()

    def check(self, cap, path, right):
        msg, tag = cap
        ok = hmac.compare_digest(tag, hmac.new(self._key, msg, hashlib.sha256).digest())
        return ok and msg == f"{path}|{right}".encode()


if __name__ == "__main__":
    store = PasswordStore()
    store.register("dharini", "correct horse battery staple")
    store.register("sam", "correct horse battery staple")      # same password
    assert store.check("dharini", "correct horse battery staple")
    assert not store.check("dharini", "wrong")
    assert not store.check("nobody", "x")
    # Salt: same password, different stored hashes. One lookup table cannot crack both.
    assert store.rows["dharini"][1] != store.rows["sam"][1]
    assert len(store.rows["dharini"][0]) == 16

    # Without salt, equal passwords give equal hashes (the weakness).
    assert hashlib.sha256(b"pw").digest() == hashlib.sha256(b"pw").digest()

    # Lockout: 5 wrong guesses lock the account, even for the right password.
    store.register("eve", "pw-eve")
    for _ in range(5):
        assert not store.check("eve", "guess")
    assert not store.check("eve", "pw-eve")

    # TOTP/HOTP against the published RFC 4226 test vectors (a public test key, not a secret).
    rfc_key = b"12345678901234567890"
    assert [hotp(rfc_key, c) for c in (0, 1, 2)] == ["755224", "287082", "359152"]
    # Same 30 s window gives the same code; the next window uses the next counter.
    assert totp(rfc_key, 1000) == totp(rfc_key, 1010) == hotp(rfc_key, 1000 // 30)
    assert totp(rfc_key, 1000) != totp(rfc_key, 1000 + 30)

    # ACL
    fs = AclFileSystem()
    fs.create("/report", "dharini")
    fs.grant("/report", "sam", {"read"})
    assert fs.read("sam", "/report") == b""
    fs.revoke("/report", "sam")
    try:
        fs.read("sam", "/report")
        raise AssertionError("revoked user must fail")
    except PermissionError:
        pass

    # Capability: holding the ticket is the right. Forging fails.
    issuer = CapabilityIssuer()
    cap = issuer.issue("/report", "read")
    assert issuer.check(cap, "/report", "read")
    assert not issuer.check(cap, "/report", "write")          # least privilege
    forged = (b"/report|write", cap[1])
    assert not issuer.check(forged, "/report", "write")
    # Weak spot: a copy of the ticket works for anyone. Revoking needs an expiry or a key change.
    stolen_copy = (cap[0], cap[1])
    assert issuer.check(stolen_copy, "/report", "read")
    print("all asserts passed")
```

**Test run:**

```
all asserts passed
```

## 7. Common mistakes

| Mistake | Why it hurts |
|---|---|
| Storing plain or unsalted hashes | One stolen file cracks everyone |
| Using a fast hash (plain SHA-256) for passwords [general knowledge] | Billions of guesses per second on a GPU |
| Using `==` to compare secrets | Timing leak. Use constant-time compare |
| Writing your own crypto | The distributed-security chapter warns against it |
| Checking access once at login only | Violates complete mediation. Check on every call |
| Default allow | Violates fail-safe defaults. Default deny |
| Giving a service full rights "to make it work" | Violates least privilege |
| Capability with no expiry or binding | A stolen copy works for anyone |
| Putting secrets in logs, backups or code | The chapter's "avoid storing secrets" tip |
| Believing MFA ends all risk | Weakest link is often a human |

## 8. How it shows up in the interview

Rubrik's loop is mostly algorithm and system-coding, with HLD follow-ups. Security appears as **design questions** ("who can restore a backup? how do you stop an admin from deleting it?") and small LLD checks (an API with permissions). The research pack lists a practice prompt: **"Immutable, retention-locked storage that survives a compromised admin"**, marked in the pack as a practice prompt from a secondary source, not a verbatim candidate report (pack opened). For that prompt, least privilege, separation of privilege (two people), and complete mediation are the words to use. See also [15-storage-snapshots-backups-retention](15-storage-snapshots-backups-retention.md).

Links:

- [D02-in-memory-file-system](../../example-questions/D02-in-memory-file-system.md): add permissions to files and directories (owner, group, other) as a follow-up.
- (I opened A10. It is about queued exclusion for one facility, not about security, so I do not link it here.)
- [14-cryptography-and-distributed-security](14-cryptography-and-distributed-security.md) for signed tokens and TLS. The HMAC ticket in this lesson's demo is the "cryptographic capability" idea of ch. 55.4 and 56.8.

**MCQs**

1. Which stores a password correctly?
   (a) plaintext (b) `sha256(password)` (c) `salt + slow_hash(password, salt)` (d) base64
   **Answer: (c).**
2. What does a salt prevent?
   (a) Online guessing (b) One precomputed table cracking all users (c) Phishing (d) Replay
   **Answer: (b).**
3. Which is easier with ACLs than capabilities?
   (a) Revoking one user's access to one file (b) Listing everything one user may access (c) Passing access to a friend (d) Offline checks
   **Answer: (a).**
4. "Check on every access" is which principle?
   (a) Open design (b) Complete mediation (c) Economy of mechanism (d) Acceptability
   **Answer: (b).**
5. Password plus a phone code is:
   (a) Two things you know (b) Two-factor: know + have (c) Mandatory access control (d) Capability
   **Answer: (b).**

**Likely follow-ups**

- "How do you stop an admin from deleting backups?" Separation of privilege: two approvers, a retention lock the admin role cannot shorten, and logs the admin cannot edit (see [15](15-storage-snapshots-backups-retention.md)). [Design opinion, not from the chapters.]
- "ACL or capability for a file API?" ACL on the object if you need easy revoke and audit. Short-lived signed tokens if you need to hand access to a third party.
- "Why not encrypt passwords instead of hashing?" Encryption can be reversed with the key. You never need the original. The chapter says hash if you can, encrypt only if you cannot.
- "How would you do rate limiting on login?" Slow down or lock after wrong guesses (chapter), track by account and by source.

## 9. Say it like this

> "First I write the threat model: what we protect, who the attacker is, and what we assume. For passwords I never store the password. I store a random salt and a slow hash of the password with that salt, and I compare in constant time. The salt means one stolen table cannot crack everyone. I add a second factor, because passwords alone are weak. For access control I check on every call, default to deny, and give the least privilege needed. An ACL sits on the object, so revoking is easy. A capability sits with the user, so I sign it, tie it to one object and one right, and give it an expiry."

## 10. Sources

- OSTEP ch. 52 to 55 (opened, extracted; sections 53.2 to 53.5, 54.1 to 54.4, 55.2 to 55.5 read closely; 54.5 to 54.7 and 55.6 skimmed).
- Research pack, immutable-storage practice prompt (opened).
- Items marked [general knowledge] or [GUESS] are mine, not from the chapters.
