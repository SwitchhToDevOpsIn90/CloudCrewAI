# Playbook: SSH and Server Hardening

**Freshness:** evidence reviewed 2026-12-23 · versions stated: none stated · docs checked: 2026-12-23 (sshd_config option precedence and the fail2ban file order, from the OpenSSH and fail2ban manual pages; ufw, the sshd -t syntax check and socket-activated SSH on newer Ubuntu releases were not checked)

## WHY

Any server with a public IP is scanned by bots within minutes of going live, constantly probing port 22 for weak passwords or default credentials. Without hardening, a single successful brute-force guess grants full server access.

## WHAT This Playbook Delivers

A hardened SSH configuration using key-based authentication only, a host firewall allowing only necessary traffic, and automated brute-force protection that bans attacking IPs — all without risking a lockout during setup.

## Prerequisites

An EC2 instance or equivalent Linux server with an existing SSH key pair already configured and confirmed working. Root or sudo access to edit system configuration files.

## Steps

1. Confirm key-based SSH access is already working before touching any configuration — never harden a connection method you have not verified first.

2. Check both the main sshd_config AND any drop-in override files in sshd_config.d/, since cloud images often set critical defaults there rather than in the main file. In OpenSSH, the first matching value wins, so an override file can silently control real behavior. The Debian and Ubuntu manual pages say the same: for each keyword the first obtained value is used, and the files in sshd_config.d are included at the start of the configuration, so their options override the main file.

3. Make hardening explicit and permanent in the main sshd_config: disable root login, limit authentication attempts, reduce the login grace period, and disable unused features like X11 forwarding.

4. Always validate the configuration syntax before restarting the SSH service. A syntax error combined with a restart can lock out all access permanently, since there is no other way in without console/rescue access.

5. Enable a host firewall, but allow SSH explicitly BEFORE enabling it. Enabling a firewall with the wrong rule order is a common, self-inflicted lockout.

6. Install brute-force protection that monitors authentication logs and automatically bans IPs after a small number of failed attempts within a time window.

7. Use a dedicated local override file for the brute-force tool's configuration rather than editing its default file directly, since package updates overwrite the default but never touch a local override. The stock file itself warns against editing it. Fail2ban reads jail.conf, then jail.d/*.conf, then jail.local, then jail.d/*.local, so a .local file under jail.d can still override jail.local; after changing anything, read the effective settings back rather than trusting the file you edited.

## Guardrail Check

Never restart the SSH service without validating configuration syntax first. Never enable a firewall without explicitly allowing the current access method first. Confirm you have console/out-of-band access (e.g., AWS Session Manager) as a fallback before making any of these changes, in case a mistake does occur.

## Reference Implementation

See github.com/SwitchhToDevOpsIn90/devops-journey, Session 17 — sshd_config hardening, ufw firewall, and fail2ban brute-force protection, all validated live on a real EC2 instance. Read directly: `session-logs/session17-ssh-hardening.md`, which records the settings applied, `sshd -t` before restarts, `ufw status verbose` (active, OpenSSH allowed, default deny incoming) and `fail2ban-client status sshd` (jail active, 0 banned). The log is the session's own summary; no pasted terminal output was read. Not seen: a failed login being banned (the jail showed 0 banned on a fresh install), the effective SSH values printed with `sshd -T`, or the firewall and jail surviving a reboot.
