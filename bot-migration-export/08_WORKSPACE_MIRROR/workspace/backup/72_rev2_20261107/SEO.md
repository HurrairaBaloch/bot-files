# YouTube SEO — revision 2

Title: How SSH Logs You In Without a Password

Description:
How SSH logs you in without a password: public-key authentication. Your private key never leaves the laptop. The laptop signs session data including the session identifier. The signature is sent to the server; the private key is not.

Password auth still sends the password through the encrypted tunnel. Public-key auth (RFC 4252) does not. The server checks authorized_keys and opens a shell.

Sources: RFC 4252 (publickey auth), RFC 4253 (SSH transport), RFC 8709 (Ed25519), OpenSSH ssh / sshd / ssh-keygen man pages.

Watch next: JWT vs Session Cookies: https://youtu.be/j757KujtgXM
(After the SSH long video goes live Nov 9 18:00 PKT, Related will switch to that video.)

Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Keys or passwords for prod? Comment below.

Pinned comment:
SSH public-key login: your laptop signs session data including the session identifier with its private key. The server verifies the signature using the public key in authorized_keys. The private key never leaves. Keys or passwords for prod? Related: JWT vs Session https://youtu.be/j757KujtgXM

Tags:
ssh public key, ssh login, ssh without password, authorized_keys, ed25519, public key authentication, openssh, linux ssh, devops, server login, rfc 4252, programming, coding, software engineering, developer

Playlist: Linux & DevOps Basics
Not made for kids. Altered content: No.
