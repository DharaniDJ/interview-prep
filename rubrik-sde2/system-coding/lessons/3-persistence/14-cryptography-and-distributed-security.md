# 14. Cryptography basics and distributed system security

**OSTEP chapters:** 56 (Protecting Information with Cryptography), 57 (Distributed System Security).
Sources I opened: [security-crypto.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/security-crypto.pdf), [security-distributed.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/security-distributed.pdf).
Previous: [13-security-authentication-access-control](13-security-authentication-access-control.md). Next: [15-storage-snapshots-backups-retention](15-storage-snapshots-backups-retention.md). Index: [00-index](00-index.md).

> Safety note. The code below uses **toy** numbers (a 12-bit RSA modulus, a 5-bit Diffie-Hellman prime) and a home-made cipher so you can see the idea. **They are not secure.** The chapter's own tip is "Developing your own ciphers: don't do it." In real work use a vetted library and a standard protocol (TLS).

## 1. The idea in plain words

### 1.1 Symmetric cryptography (ch. 56.2)

You have plaintext `P`, a key `K`, and an algorithm. `C = E(P, K)` turns it into ciphertext. `P = D(C, K)` turns it back. **One shared key** both ways. The chapter's rules:

- The algorithm is public. **All the protection comes from the secrecy of the key.** (The chapter puts this in capitals.)
- Use a known strong cipher. **AES** is the chapter's example. Do not invent your own.
- Bonus: if an attacker flips bits in `C`, the result decrypts to garbage. A hash of the plaintext sent along helps you detect it, so crypto also helps **integrity**.
- Brute force means trying all keys. So use long keys: AES keys are at least 128 bits, which means about 2^127 guesses on average. A weak way to pick keys (the chapter's example: one of 32 possible keys) makes it trivial.

Problem: how do two strangers share the key in the first place? (**Key distribution**.)

### 1.2 Public key cryptography (ch. 56.3)

Two keys. A **private key** you never share. A **public key** you give to everyone.

- **Sign** (authenticity): you use your **private** key. Anyone with your **public** key can check it. Only you could have made it.
- **Encrypt for someone** (secrecy): use **their public key**. Only their private key opens it.
- For both, you need two key pairs and two steps (the chapter's Alice and Bob example).

It removes the need to ship a secret key. You still must be sure a public key **really belongs** to who you think. That is the next section.

Public key math is slow. So systems use public key **only to start** and symmetric keys for the bulk of the data [this last part is the chapter's SSL/TLS section, below].

### 1.3 Cryptographic hashes (ch. 56.4)

A hash maps any input to a fixed-size value. A **cryptographic** hash has three properties, as listed in the chapter:

1. Infeasible to find two inputs with the same hash.
2. Any input change gives an unpredictable change in the hash.
3. Infeasible to learn anything about the input from the hash.

Uses: integrity checks, storing salted password hashes, and **digital signatures**: hash the data, then encrypt (sign) only the hash with the private key. Why encrypt the hash? Because anyone can run a hash. An attacker would change the message and recompute the hash. If the hash is signed, the attacker cannot forge it (chapter footnote). The chapter notes that **SHA-1** was broken (collisions) in 2017, and points to SHA-3 as a standard choice. I did not read the details past that line.

**HMAC** (my addition [general knowledge]): a hash **with a shared secret key**. It proves "someone who has the key made this", cheaply. Python: `hmac.new(key, msg, hashlib.sha256)`.

### 1.4 Cryptography and the operating system (ch. 56.6, 56.7)

- If the key sits on the same machine as the encrypted data, the OS can read both. Crypto protects against someone who **cannot** reach the key.
- **At-rest encryption**: store data encrypted on disk. Can be done per record, block, file or whole file system, by apps, libraries, file systems or drivers. **Full disk encryption** (BitLocker and FileVault are the chapter's examples) encrypts the whole device.
- Encrypted data cannot be used in most computation until it is decrypted.

### 1.5 Distributed system security (ch. 57)

On a network an attacker can **copy, replay, alter, destroy and delay** messages (the chapter's list). Parts:

| Need | Tool |
|---|---|
| Who is on the other end? | Authentication: **public key** (best for a site proving itself to many users) or **password** (best when only two parties share it) |
| Is this really their public key? | A **certificate**: a signed bundle of "name + public key", signed by a trusted third party. If you can check that signature, you can trust the key. |
| Keep the data secret and unchanged | A fresh **symmetric session key** per connection |
| Agree on that key over an open network | **Diffie-Hellman** key exchange (two parties build a shared secret without sending it) |
| Stop copies of old messages | Include something fresh (a **nonce**, a sequence number, a timestamp) so a **replay** fails |
| Stay logged in | A **session cookie**, which is a trade-off: it replaces the password after the first login |

**The TLS idea (SSL/TLS, ch. 57.5).** The chapter says use **TLS**; SSL is insecure ("use TLS"; TLS 1.3 was current as of 2020 in the text). The concept: move encrypted data through an ordinary socket. To start a connection:

1. **Negotiate**: client and server agree on ciphers, hash, and key-exchange method.
2. **Authenticate** the server (optionally the client): the server sends its **certificate**; the client uses the public key in it.
3. **Key exchange**: Diffie-Hellman, with the server **signing** its messages with its private key. This stops a man-in-the-middle from sitting in the exchange.
4. **Use the fresh symmetric key** (the chapter's example: AES with 256-bit keys) to encrypt data and a secure hash for integrity.

Best practice in the chapter: a **brand-new symmetric key for each connection**, even to the same partner.

**Man-in-the-middle (MITM):** an attacker sits between you and the server and relays messages, pretending to be each to the other. Diffie-Hellman alone cannot stop it, because you do not know **who** you are sharing a key with. That is why DH is **authenticated** with a certificate and signature. Defense = certificates plus signed handshakes.

**Key distribution** in practice: public keys travel inside certificates signed by a trusted authority [the "certificate authority" name is general knowledge; the chapter speaks of a trusted party whose signature everyone can check]. Secret keys should be generated per connection by DH, not shipped. The chapter also notes that other schemes exist, such as authentication servers (Kerberos is its example), and says it will not go deep.

**Other things the chapter does:** it warns that bad key distribution undermines everything, and that you should "foreswear ever trying to roll your own crypto" (its words in a footnote).

## 2. Real-life analogy

- **Symmetric key** = a house key copied for you and your friend. Fast to use. How do you hand over the copy safely?
- **Public key** = a **mailbox slot**. Anyone can drop a letter in (encrypt with the public key). Only the owner has the key to open the box (private key).
- **Signature** = a **wax seal** with a ring only you own. Anyone can compare it with the picture of your seal on file (public key). They cannot make a new seal.
- **Certificate** = the **notary's stamp** on a page saying "this seal picture belongs to Ana".
- **Diffie-Hellman** = two people mix paint. Each picks a secret color, they swap the mixed buckets in public, then each adds their own secret color. Both end up with the same final color. A watcher sees only the mixed buckets.
- **Replay** = recording a valid "open the door" voice command and playing it again.

| Story | Real part |
|---|---|
| Copied key | Shared symmetric key |
| Mailbox slot | Public key (encrypt for owner) |
| Wax seal and ring | Signature and private key |
| Notary stamp | Certificate |
| Paint mixing | Diffie-Hellman |
| Replaying a recording | Replay attack |
| New voice code each time | Nonce or sequence number |

## 3. Diagram

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: hello, my supported ciphers
    S->>C: chosen cipher + certificate (name, public key, CA signature)
    C->>C: check certificate signature
    S->>C: DH public value, signed with server private key
    C->>S: DH public value
    Note over C,S: both compute the same session key
    C->>S: data, encrypted + integrity-checked (new key per connection)
```

```
Alice                         Mallory (man in the middle)                 Bob
 sends DH value  ---------->  replaces with her own value  ----------->    gets Mallory's
 gets Mallory's  <-----------  replaces Bob's with her own <-----------    sends DH value
Defense: Bob SIGNS his DH value; Alice checks the signature with Bob's certified public key.
```

## 4. The OSTEP C idea in a few lines

The chapter says using SSL in a program is "intricate": particular libraries and a sequence of calls to set up the connection. It does not give code. The shape, in pseudo-calls (mine, not from the chapter):

```c
// pseudo-code: the order matters, the names are placeholders
ctx = tls_new_context();             // choose protocol version, ciphers
tls_load_trusted_certificates(ctx);  // who do we trust to sign certificates?
sock = tcp_connect("server", 443);
tls = tls_wrap(ctx, sock);           // the handshake runs here
tls_write(tls, "GET /", 5);          // bytes are now encrypted and integrity-checked
```

Takeaway: you call a **library**. You never write the cipher.

## 5. Worked numbers

| Item | Math | Result |
|---|---|---|
| AES-128 brute force | average about 2^127 guesses | out of reach (chapter) |
| Weak key choice from 32 possibilities | 32 guesses | trivial (chapter) |
| SHA-256 output | 256 bits | 32 bytes, 64 hex characters |
| Hash avalanche | change 1 character, about half of 256 bits flip | demo: more than 60 bits differ (real run) |
| My toy RSA | N = 61 x 53 = 3233 | a wrong message verifies by luck about 1 in 3233; real keys use 2048 bits or more [general knowledge] |
| Toy DH | p = 23, g = 5 | shared secret is 2 digits; real DH uses very large primes |
| Cost of public key vs symmetric | Public key is much slower [general knowledge, the reason TLS switches to symmetric] | |

Toy DH by hand with private keys 6 and 15 (the demo's values):
A sends 5^6 mod 23 = 8. B sends 5^15 mod 23 = 19. A computes 19^6 mod 23 = 2. B computes 8^15 mod 23 = 2. Shared secret = 2.

## 6. Runnable demo: hashes, HMAC, toy signature, toy DH, certificate, and a replay-safe channel

**Brute force.** Send data plus a plain hash. An attacker changes the data and recomputes the hash. No protection.

**Thought process.**

- Integrity against an attacker needs a **secret** in the check: an HMAC (shared key) or a signature (private key).
- A signature lets many people verify without sharing a secret.
- A certificate ties a name to a public key through a signature.
- A fresh session key from DH keeps each connection separate.
- A **sequence number inside the MAC** makes a replayed or reordered packet fail.

**Better approach.** The code below does it all with tiny toy numbers. The "cipher" is an XOR with a keystream made from HMAC, only to show the idea. Keys come from `secrets` and are never printed. Two review fixes: the channel now **encrypts first and then MACs** (encrypt-then-MAC, and it checks the MAC before decrypting), and it uses **two keys derived from one master key** (never one key for two jobs). The last block is **envelope encryption** (section 6b).

**Complexity.** Hash, HMAC: O(message size). Toy signing: one modular exponent. Channel: O(1) state per direction.

**Thread note.** The `SecureChannel` keeps send and receive counters. Two threads sending on one channel need a `threading.Lock` around "take the next number and build the packet" (the GIL does not make `seq = x; x += 1` atomic). Ask the interviewer which classes you may use.

```python
# Lesson 14 demo: hashes, HMAC, a TOY signature, a TOY key exchange,
# and a TLS-shaped handshake. Everything here is for learning only.
# The toy numbers are tiny and NOT secure. Never roll your own crypto.
import hashlib
import hmac
import secrets


# ---- Hash: tiny change in, completely different out ----
def bits_different(a, b):
    return sum(bin(x ^ y).count("1") for x, y in zip(a, b))


# ---- Toy symmetric cipher: XOR with a keystream made from HMAC. Teaching only. ----
def keystream(key, nonce, n):
    out = b""
    counter = 0
    while len(out) < n:
        out += hmac.new(key, nonce + counter.to_bytes(8, "big"), hashlib.sha256).digest()
        counter += 1
    return out[:n]


def toy_encrypt(key, nonce, plain):
    ks = keystream(key, nonce, len(plain))
    return bytes(p ^ k for p, k in zip(plain, ks))


toy_decrypt = toy_encrypt     # XOR twice gives the original


# ---- Toy RSA (textbook, tiny primes) for signatures ----
P, Q = 61, 53
N = P * Q                      # 3233
PHI = (P - 1) * (Q - 1)        # 3120
E = 17
D = pow(E, -1, PHI)            # private exponent (Python 3.8+)


def toy_sign(message):
    h = int.from_bytes(hashlib.sha256(message).digest(), "big") % N
    return pow(h, D, N)          # only the private key holder can do this


def toy_verify(message, sig):
    h = int.from_bytes(hashlib.sha256(message).digest(), "big") % N
    return pow(sig, E, N) == h   # anyone with the public key (N, E) can check


# ---- Toy Diffie-Hellman ----
DH_P, DH_G = 23, 5


def dh_public(private):
    return pow(DH_G, private, DH_P)


def dh_shared(other_public, private):
    return pow(other_public, private, DH_P)


# ---- Certificate idea: a CA signs (name, public key) ----
def make_cert(name, pubkey_text):
    body = f"{name}|{pubkey_text}".encode()
    return body, toy_sign(body)          # here the CA uses the toy key above


def verify_cert(cert):
    body, sig = cert
    return toy_verify(body, sig)


# ---- Separate keys for separate jobs: derive them from one master key ----
def derive(master, label):
    return hmac.new(master, label, hashlib.sha256).digest()


# ---- Channel: encrypt, then MAC (seq + nonce + ciphertext). Replay and tamper fail. ----
class SecureChannel:
    def __init__(self, master):
        # Never use one key for two jobs (cipher and MAC). Derive one per job.
        self.enc_key = derive(master, b"enc")
        self.mac_key = derive(master, b"mac")
        self.send_seq = 0
        self.recv_seq = 0

    def send(self, plain):
        seq = self.send_seq
        self.send_seq += 1
        # The sequence number doubles as a never-repeating nonce for the toy cipher.
        nonce = seq.to_bytes(12, "big")
        cipher = toy_encrypt(self.enc_key, nonce, plain)
        tag = hmac.new(self.mac_key, seq.to_bytes(8, "big") + cipher, hashlib.sha256).digest()
        return seq, cipher, tag

    def receive(self, packet):
        seq, cipher, tag = packet
        good = hmac.new(self.mac_key, seq.to_bytes(8, "big") + cipher, hashlib.sha256).digest()
        # Check the MAC BEFORE decrypting anything.
        if not hmac.compare_digest(tag, good):
            raise ValueError("tampered")
        if seq != self.recv_seq:
            raise ValueError("replay or reorder")
        self.recv_seq += 1
        return toy_decrypt(self.enc_key, seq.to_bytes(12, "big"), cipher)


# ---- Envelope encryption: a data key per object, wrapped by a key-encryption key (KEK) ----
class KeyVault:
    """Holds the KEK. Only wrap and unwrap are offered; the KEK never leaves."""

    def __init__(self):
        self._kek = secrets.token_bytes(32)

    def wrap(self, data_key):
        nonce = secrets.token_bytes(12)
        wrapped = toy_encrypt(self._kek, nonce, data_key)
        tag = hmac.new(self._kek, nonce + wrapped, hashlib.sha256).digest()
        return nonce, wrapped, tag

    def unwrap(self, blob):
        nonce, wrapped, tag = blob
        good = hmac.new(self._kek, nonce + wrapped, hashlib.sha256).digest()
        if not hmac.compare_digest(tag, good):
            raise ValueError("wrapped key damaged or wrong KEK")
        return toy_encrypt(self._kek, nonce, wrapped)


def seal(vault, plain):
    """New random data key per object. Store: wrapped key + nonce + ciphertext."""
    data_key = secrets.token_bytes(32)
    nonce = secrets.token_bytes(12)
    return vault.wrap(data_key), nonce, toy_encrypt(data_key, nonce, plain)


def unseal(vault, sealed):
    wrapped, nonce, cipher = sealed
    return toy_decrypt(vault.unwrap(wrapped), nonce, cipher)


def rotate(old_vault, new_vault, sealed):
    """Rotate the KEK by re-wrapping the small data key. The big ciphertext is untouched."""
    wrapped, nonce, cipher = sealed
    return new_vault.wrap(old_vault.unwrap(wrapped)), nonce, cipher


if __name__ == "__main__":
    # Hash avalanche
    h1 = hashlib.sha256(b"transfer $100").digest()
    h2 = hashlib.sha256(b"transfer $101").digest()
    assert len(h1) == 32 and h1 != h2
    assert bits_different(h1, h2) > 60          # about half of 256 bits flip

    # Integrity needs a key: attacker can recompute a plain hash, not an HMAC.
    key = secrets.token_bytes(32)
    msg = b"pay alice 10"
    tag = hmac.new(key, msg, hashlib.sha256).digest()
    forged = b"pay mallory 10"
    attacker_tag = hashlib.sha256(forged).digest()
    assert not hmac.compare_digest(attacker_tag, hmac.new(key, forged, hashlib.sha256).digest())
    assert hmac.compare_digest(tag, hmac.new(key, msg, hashlib.sha256).digest())

    # Toy symmetric cipher round trip
    nonce = secrets.token_bytes(12)
    cipher = toy_encrypt(key, nonce, b"hello backup")
    assert cipher != b"hello backup"
    assert toy_decrypt(key, nonce, cipher) == b"hello backup"

    # Toy signature
    sig = toy_sign(b"update v2")
    assert toy_verify(b"update v2", sig)
    # SHA-256 is fixed, so this result is the same every run. With N = 3233 a wrong
    # message would verify by luck about 1 time in 3233. Real keys are 2048 bits or more.
    assert not toy_verify(b"update v3", sig)

    # Toy DH: both sides get the same secret; an eavesdropper sees only public values.
    a_priv, b_priv = 6, 15
    assert dh_shared(dh_public(b_priv), a_priv) == dh_shared(dh_public(a_priv), b_priv)

    # Certificate: signed (name, key). A changed key breaks the signature.
    cert = make_cert("server.example", "PUBKEY-123")
    assert verify_cert(cert)
    evil = (b"server.example|PUBKEY-EVIL", cert[1])
    assert not verify_cert(evil)

    # TLS-shaped flow: derive a fresh session key per connection, then MAC with sequence numbers.
    shared = dh_shared(dh_public(b_priv), a_priv)
    session_key = hmac.new(b"handshake", shared.to_bytes(4, "big"), hashlib.sha256).digest()
    client, server = SecureChannel(session_key), SecureChannel(session_key)
    p1 = client.send(b"GET /file")
    assert p1[1] != b"GET /file"                # the payload really is encrypted
    assert server.receive(p1) == b"GET /file"
    try:
        server.receive(p1)                      # replayed packet
        raise AssertionError("replay must fail")
    except ValueError:
        pass
    p2 = client.send(b"GET /other")
    tampered = (p2[0], bytes([p2[1][0] ^ 1]) + p2[1][1:], p2[2])   # flip one bit
    try:
        server.receive(tampered)
        raise AssertionError("tamper must fail")
    except ValueError:
        pass
    # Envelope encryption: round trip, rotate the KEK, old KEK no longer needed.
    v1, v2 = KeyVault(), KeyVault()
    sealed = seal(v1, b"backup block 17")
    assert unseal(v1, sealed) == b"backup block 17"
    rotated = rotate(v1, v2, sealed)
    assert rotated[2] == sealed[2]              # ciphertext bytes did not change
    assert unseal(v2, rotated) == b"backup block 17"
    try:
        unseal(v2, sealed)                      # old wrapped key under the new KEK fails
        raise AssertionError("must fail")
    except ValueError:
        pass
    # Two objects get two different data keys (one leak does not open the rest).
    s1, s2 = seal(v1, b"same"), seal(v1, b"same")
    assert s1[2] != s2[2]
    print("all asserts passed")
```

**Test run:**

```
all asserts passed
```

### 6b. Envelope encryption (how backup data is usually protected)

**Problem.** You have millions of backup objects. Encrypting all of them with one key means one leak opens everything, and rotating that key means re-encrypting petabytes.

**Idea.** Give **each object its own random data key** and encrypt the object with it. Then **wrap** (encrypt) that small data key with a **key-encryption key (KEK)** held in a vault. Store the wrapped key next to the object. To read, ask the vault to unwrap the data key. To **rotate** the KEK, unwrap and re-wrap only the small data keys. The big ciphertext never changes. (This is general practice; the chapter covers the base ideas: key secrecy, at-rest encryption, and that the key must not sit next to the data.)

**Complexity.** Seal and open are O(object size). Rotation is O(number of objects) tiny operations, not O(bytes).

**Thread note.** The demo is single-threaded. A real vault is shared, so it needs its own access control (lesson [13](13-security-authentication-access-control.md)) and rate limits. Ask the interviewer which classes you may use.

The `KeyVault`, `seal`, `unseal` and `rotate` functions are in the demo above. No key or secret is printed. The toy cipher is for teaching only. Use AES-GCM or similar from a vetted library in real work.

## 7. Common mistakes

| Mistake | Fact |
|---|---|
| "Encrypt = authenticated" | Encryption alone may not prove who made it. Use a MAC or a signature |
| Plain hash as a MAC | An attacker recomputes it. Use HMAC |
| Rolling your own cipher or protocol | Chapter: do not |
| Hard-coding keys in code | Chapter's "avoid storing secrets" tip |
| Reusing one key forever | Chapter: fresh key per connection |
| One key for both the cipher and the MAC | Derive one key per job (the demo does) |
| Encrypting but not authenticating | Use encrypt-then-MAC or an authenticated mode such as AES-GCM [general knowledge] |
| One key for all backup objects | Envelope encryption: a data key per object, wrapped by a KEK |
| Diffie-Hellman with no authentication | Open to man-in-the-middle |
| Trusting a public key because it arrived with the message | Trust comes from a **signature you can verify**, not from the path it travelled |
| Ignoring replay | Add nonce or sequence number inside the signed or MAC'd data |
| Using SSL | Use TLS (chapter) |
| Using `==` on tags | Use `hmac.compare_digest` |
| Encrypting at rest but keeping the key next to the data | The OS (or anyone on the box) can read both |

## 8. How it shows up in the interview

[GUESS] Security is a follow-up topic at Rubrik, not a main round. Evidence: the research pack (opened) has one security-flavoured prompt, "Immutable, retention-locked storage that survives a compromised admin" (from a secondary source, not a verbatim report), and no other security line. The Rubrik interview document (opened) describes the business as securing data, with "Zero Trust Data Security" and protection against "cyberattacks, malicious insiders". So backup-system follow-ups such as "encrypt at rest and in transit" or "how do you stop a compromised admin?" are plausible. I did not open any Rubrik product page, so I make no claim about their product.

Links:

- [15-storage-snapshots-backups-retention](15-storage-snapshots-backups-retention.md): checksums, immutability and encryption at rest.
- [08-data-integrity-checksums](08-data-integrity-checksums.md): checksums on disk (the integrity side, no secret needed).
- [13-security-authentication-access-control](13-security-authentication-access-control.md): who may do what.
- [A11-parallel-file-copy-pread-pwrite](../../example-questions/A11-parallel-file-copy-pread-pwrite.md): end-to-end checksum after a big copy.

**MCQs**

1. To prove a message came from Ana and no one can forge it, Ana should:
   (a) Hash it (b) Sign it with her private key (c) Encrypt with her public key (d) Base64 it
   **Answer: (b).**
2. Why does TLS switch to a symmetric key after the handshake?
   (a) Symmetric is much faster for bulk data (b) It is more secret (c) Certificates require it (d) It avoids replay
   **Answer: (a).** The reason "faster" is my general knowledge; the chapter says to use symmetric crypto for the data once the partner is authenticated.
3. What stops a man-in-the-middle in a DH exchange?
   (a) A longer prime (b) Authenticating the DH messages with a signature the client can check via a certificate (c) UDP (d) A salt
   **Answer: (b).**
4. Why sign a hash and not the whole file?
   (a) Cheaper: sign 32 bytes instead of the file, same protection if the hash is cryptographic (b) Hash is secret (c) Needed for AES (d) Faster downloads
   **Answer: (a).**
5. A server replies to a replayed packet with the same valid answer. Missing piece?
   (a) Longer key (b) A fresh nonce or sequence number in the authenticated data (c) A salt (d) A bigger hash
   **Answer: (b).**

**Likely follow-ups**

- "Symmetric or public key for backups at rest?" Symmetric (AES) for the data. Wrap the data key with a key you protect separately [general practice; the chapter covers at-rest encryption and key secrecy].
- "Where does the key live?" Not next to the data. A separate key manager or hardware [general practice].
- "How do you rotate keys?" Re-wrap the data keys, not the data. [General practice.]
- "How does a client know a server is real?" Certificate chain to a trusted signer, then the signed handshake.
- "Hash vs HMAC vs signature?" No key, shared key, key pair.

## 9. Say it like this

> "Symmetric crypto uses one shared key, and all the security is the secrecy of that key. It is fast, but sharing the key is hard. Public key crypto uses a pair. I sign with my private key, and anyone can verify with my public key. A certificate is a trusted party's signature on a name and a public key, so I know whose key it is. TLS uses all of it. The server proves who it is with its certificate, both sides do a Diffie-Hellman exchange that the server signs, and then they use a fresh symmetric key for the data. A sequence number inside the authenticated data stops replays. I never write my own cipher. I use a library, and I keep keys away from the data they protect."

## 10. Sources

- OSTEP ch. 56 and 57 (opened, extracted; sections 56.2 to 56.4, 56.6, 56.7, 57.3 to 57.5 read closely; 57.6, 57.7 skimmed; 56.5 and 56.8 skimmed).
- The toy values and the HMAC channel are my teaching code, not from the book.
- Items marked [general knowledge] or [GUESS] are mine.
