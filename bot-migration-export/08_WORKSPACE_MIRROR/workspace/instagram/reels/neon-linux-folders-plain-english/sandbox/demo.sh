#!/bin/bash
# fresh bash, real outputs
echo '$ cd /settings'; bash -c 'cd /settings' 2>&1
echo '$ ls -d /bin /etc /home /var /tmp'; ls -d /bin /etc /home /var /tmp
echo '$ ls /'; ls /
echo '$ cd /etc && pwd'; (cd /etc && pwd)
echo '$ ls -d /var/log'; ls -d /var/log
echo '$ ls /bin | grep -x -e ls -e cp -e mv'; ls /bin | grep -x -e ls -e cp -e mv
echo '$ ls -d /etc/hostname /etc/passwd'; ls -d /etc/hostname /etc/passwd
bash --version | head -1
