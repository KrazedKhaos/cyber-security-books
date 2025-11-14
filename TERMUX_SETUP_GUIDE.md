# Complete Termux Setup Guide for Infinix Hot 60i
## Ethical Hacking & Penetration Testing Environment

> **⚠️ LEGAL DISCLAIMER**: This guide is for educational purposes and authorized security testing only. Unauthorized hacking is illegal. Always obtain proper authorization before testing any systems.

---

## Table of Contents
1. [Initial Termux Setup](#1-initial-termux-setup)
2. [Storage & Permissions](#2-storage--permissions)
3. [System Update & Essential Packages](#3-system-update--essential-packages)
4. [Kali NetHunter Installation](#4-kali-nethunter-installation)
5. [Security Tools Installation](#5-security-tools-installation)
6. [Termux Widgets & Automation](#6-termux-widgets--automation)
7. [GUI Setup (VNC)](#7-gui-setup-vnc)
8. [Troubleshooting](#8-troubleshooting)

---

## 1. Initial Termux Setup

### Step 1.1: First Launch
```bash
# Open Termux and wait for initial setup to complete
# You'll see a welcome message and command prompt ($)
```

### Step 1.2: Change Repository Mirror (Important for Speed)
```bash
# Select nearest mirror for faster downloads
termux-change-repo
```
**Instructions:**
- Use volume buttons to navigate
- Select "Mirror Group" → "Mirrors by Albatross"
- Press Enter to confirm

### Step 1.3: Grant Storage Permission
```bash
termux-setup-storage
```
**Action Required:** Tap "Allow" when Android prompts for storage access

---

## 2. Storage & Permissions

### Step 2.1: Verify Storage Access
```bash
# Check if storage is mounted
ls ~/storage

# You should see:
# dcim, downloads, movies, music, pictures, shared
```

### Step 2.2: Create Working Directories
```bash
# Create organized folder structure
cd ~
mkdir -p ~/hacking-tools
mkdir -p ~/scripts
mkdir -p ~/wordlists
mkdir -p ~/projects
mkdir -p ~/.shortcuts  # For Termux Widget
```

---

## 3. System Update & Essential Packages

### Step 3.1: Update Package Lists
```bash
# Update package repositories
pkg update -y

# Upgrade all packages
pkg upgrade -y
```

### Step 3.2: Install Essential Packages
```bash
# Core utilities
pkg install -y wget curl git nano vim openssh

# Development tools
pkg install -y python python-pip nodejs ruby golang rust

# Network tools
pkg install -y nmap netcat-openbsd dnsutils whois traceroute

# Compression & file tools
pkg install -y zip unzip tar gzip bzip2 p7zip

# System utilities
pkg install -y htop tmux screen termux-api proot-distro

# Build tools
pkg install -y clang make cmake autoconf automake

# Additional utilities
pkg install -y figlet toilet lolcat cmatrix neofetch
```

### Step 3.3: Install Termux API (Connect to Termux:API app)
```bash
pkg install -y termux-api
```

### Step 3.4: Verify Installation
```bash
# Check Python version
python --version

# Check Node.js version
node --version

# Check Git version
git --version
```

---

## 4. Kali NetHunter Installation

### Method 1: Using proot-distro (Recommended)

#### Step 4.1: Install proot-distro
```bash
pkg install -y proot-distro
```

#### Step 4.2: List Available Distributions
```bash
proot-distro list
```

#### Step 4.3: Install Kali Linux
```bash
# Install Kali Linux (this will take 10-30 minutes)
proot-distro install kali

# Or install Debian/Ubuntu if Kali is not available
# proot-distro install debian
```

#### Step 4.4: Login to Kali
```bash
# Start Kali Linux
proot-distro login kali

# You're now in Kali Linux!
# Prompt will change to: root@localhost:~#
```

#### Step 4.5: Update Kali System
```bash
# Inside Kali Linux
apt update && apt upgrade -y

# Install Kali tools metapackage
apt install -y kali-linux-core

# Or install specific tool categories:
# apt install -y kali-tools-top10
# apt install -y kali-tools-web
# apt install -y kali-tools-wireless
```

#### Step 4.6: Exit Kali
```bash
exit  # Returns to Termux
```

### Method 2: Using Andronix (Alternative)

#### Step 4.7: Manual NetHunter Installation
```bash
cd ~
wget -O install-nethunter-termux https://offs.ec/2MceZWr
chmod +x install-nethunter-termux
./install-nethunter-termux
```

---

## 5. Security Tools Installation

### Step 5.1: Python Security Tools
```bash
# Update pip
pip install --upgrade pip

# Install common security libraries
pip install requests beautifulsoup4 scapy pycryptodome

# Install penetration testing tools
pip install sqlmap-dev
pip install wfuzz
pip install impacket
pip install pwntools
pip install paramiko
```

### Step 5.2: Install Metasploit Framework
```bash
cd ~/hacking-tools
curl https://raw.githubusercontent.com/rapid7/metasploit-omnibus/master/config/templates/metasploit-framework-wrappers/msfupdate.erb > msfinstall
chmod 755 msfinstall
./msfinstall
```

### Step 5.3: Install Popular Hacking Tools
```bash
# Hydra (Password cracker)
pkg install -y hydra

# Aircrack-ng (WiFi security)
pkg install -y aircrack-ng

# SQLMap (SQL injection)
cd ~/hacking-tools
git clone --depth 1 https://github.com/sqlmapproject/sqlmap.git sqlmap-dev
cd sqlmap-dev
python sqlmap.py --version

# Nikto (Web scanner)
cd ~/hacking-tools
git clone https://github.com/sullo/nikto
cd nikto/program
chmod +x nikto.pl

# theHarvester (OSINT)
pip install theHarvester

# Sublist3r (Subdomain enumeration)
cd ~/hacking-tools
git clone https://github.com/aboul3la/Sublist3r.git
cd Sublist3r
pip install -r requirements.txt

# Sherlock (Username search)
cd ~/hacking-tools
git clone https://github.com/sherlock-project/sherlock.git
cd sherlock
pip install -r requirements.txt

# Social Engineering Toolkit (SET)
cd ~/hacking-tools
git clone https://github.com/trustedsec/social-engineer-toolkit/ setoolkit/
cd setoolkit
pip install -r requirements.txt
```

### Step 5.4: Install Wordlists
```bash
# Download SecLists
cd ~/wordlists
git clone --depth 1 https://github.com/danielmiessler/SecLists.git

# Download RockYou wordlist
cd ~/wordlists
wget https://github.com/brannondorsey/naive-hashcat/releases/download/data/rockyou.txt
```

### Step 5.5: Install Additional Tools
```bash
# Nmap scripts
pkg install -y nmap

# Netcat
pkg install -y netcat-openbsd

# Wireshark (tshark - terminal version)
pkg install -y tshark

# John the Ripper
pkg install -y john

# Hashcat (if available)
pkg install -y hashcat
```

---

## 6. Termux Widgets & Automation

### Step 6.1: Create Quick Launch Scripts

#### Script 1: Start Kali
```bash
cat > ~/.shortcuts/start-kali.sh << 'EOF'
#!/data/data/com.termux/files/usr/bin/bash
figlet "Kali Linux" | lolcat
echo "Starting Kali NetHunter..."
proot-distro login kali
EOF

chmod +x ~/.shortcuts/start-kali.sh
```

#### Script 2: Network Scan
```bash
cat > ~/.shortcuts/network-scan.sh << 'EOF'
#!/data/data/com.termux/files/usr/bin/bash
figlet "Network Scan" | lolcat
echo "Scanning local network..."
ip route | grep default
nmap -sn 192.168.1.0/24
EOF

chmod +x ~/.shortcuts/network-scan.sh
```

#### Script 3: System Info
```bash
cat > ~/.shortcuts/system-info.sh << 'EOF'
#!/data/data/com.termux/files/usr/bin/bash
clear
figlet "System Info" | lolcat
echo ""
neofetch
echo ""
echo "=== Storage ==="
df -h | grep -E "Filesystem|/data"
echo ""
echo "=== Memory ==="
free -h
echo ""
echo "=== Network ==="
ifconfig 2>/dev/null || ip addr
EOF

chmod +x ~/.shortcuts/system-info.sh
```

#### Script 4: Update All
```bash
cat > ~/.shortcuts/update-all.sh << 'EOF'
#!/data/data/com.termux/files/usr/bin/bash
figlet "Update System" | lolcat
echo "Updating Termux packages..."
pkg update -y && pkg upgrade -y
echo ""
echo "Updating Python packages..."
pip list --outdated --format=freeze | grep -v '^\-e' | cut -d = -f 1 | xargs -n1 pip install -U
echo ""
echo "Update complete!"
EOF

chmod +x ~/.shortcuts/update-all.sh
```

### Step 6.2: Configure Termux Widget
1. Long-press on your home screen
2. Select "Widgets"
3. Find "Termux:Widget"
4. Drag it to your home screen
5. Tap the widget to see your scripts

### Step 6.3: Termux Boot Setup
```bash
# Create boot script directory
mkdir -p ~/.termux/boot

# Create auto-start SSH server script
cat > ~/.termux/boot/start-sshd.sh << 'EOF'
#!/data/data/com.termux/files/usr/bin/bash
termux-wake-lock
sshd
EOF

chmod +x ~/.termux/boot/start-sshd.sh
```

### Step 6.4: Termux Tasker Integration
Create task automation scripts:
```bash
mkdir -p ~/.termux/tasker

# Example: Auto-backup script
cat > ~/.termux/tasker/backup.sh << 'EOF'
#!/data/data/com.termux/files/usr/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
tar -czf ~/storage/downloads/termux-backup-$DATE.tar.gz \
  ~/hacking-tools \
  ~/scripts \
  ~/.termux \
  ~/.shortcuts
echo "Backup created: termux-backup-$DATE.tar.gz"
EOF

chmod +x ~/.termux/tasker/backup.sh
```

---

## 7. GUI Setup (VNC)

### Step 7.1: Install VNC Server
```bash
pkg install -y x11-repo
pkg install -y tigervnc xfce4
```

### Step 7.2: Configure VNC
```bash
# Create VNC startup script
cat > ~/start-vnc.sh << 'EOF'
#!/data/data/com.termux/files/usr/bin/bash
vncserver -localhost no -geometry 1920x1080 -depth 24
EOF

chmod +x ~/start-vnc.sh
```

### Step 7.3: Start VNC Server
```bash
# First time setup - set password
vncserver

# You'll be prompted to set a VNC password
# Enter a password (6-8 characters)
```

### Step 7.4: Connect to VNC
1. Install "VNC Viewer" from Play Store
2. Open VNC Viewer
3. Create new connection:
   - Address: `localhost:5901`
   - Name: "Termux GUI"
4. Connect and enter your VNC password

### Step 7.5: Stop VNC Server
```bash
vncserver -kill :1
```

---

## 8. Troubleshooting

### Issue 1: Package Installation Fails
```bash
# Clear package cache
pkg clean

# Reset repositories
termux-change-repo

# Try again
pkg update && pkg upgrade
```

### Issue 2: Storage Permission Denied
```bash
# Re-grant storage permission
termux-setup-storage

# Check permissions in Android Settings:
# Settings → Apps → Termux → Permissions → Storage → Allow
```

### Issue 3: Kali Login Fails
```bash
# Reinstall proot-distro
pkg reinstall proot-distro

# Remove and reinstall Kali
proot-distro remove kali
proot-distro install kali
```

### Issue 4: Python Package Installation Fails
```bash
# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install with no cache
pip install --no-cache-dir <package-name>
```

### Issue 5: Out of Storage Space
```bash
# Check storage usage
du -sh ~/* | sort -h

# Clean package cache
pkg clean
apt clean  # Inside Kali

# Remove unnecessary files
rm -rf ~/.cache/*
```

### Issue 6: Termux API Not Working
```bash
# Reinstall Termux:API app from F-Droid
# Then reinstall package
pkg reinstall termux-api
```

---

## Essential Commands Reference

### Termux Management
```bash
# Update packages
pkg update && pkg upgrade

# Search for packages
pkg search <package-name>

# Install package
pkg install <package-name>

# Remove package
pkg uninstall <package-name>

# List installed packages
pkg list-installed
```

### Kali Linux Management
```bash
# Start Kali
proot-distro login kali

# Start Kali as specific user
proot-distro login kali --user <username>

# List installed distributions
proot-distro list

# Backup Kali
proot-distro backup kali

# Restore Kali
proot-distro restore kali
```

### SSH Server
```bash
# Start SSH server
sshd

# Stop SSH server
pkill sshd

# Set password for SSH
passwd

# Find your IP address
ifconfig | grep inet
```

### File Management
```bash
# Navigate to shared storage
cd ~/storage/shared

# Copy from Termux to Downloads
cp ~/file.txt ~/storage/downloads/

# Create symbolic link
ln -s ~/storage/shared/folder ~/shortcut
```

---

## Security Best Practices

1. **Keep Everything Updated**
   ```bash
   pkg update && pkg upgrade -y
   ```

2. **Use Strong Passwords**
   - Set strong VNC password
   - Set strong SSH password with `passwd`

3. **Backup Regularly**
   ```bash
   tar -czf ~/storage/downloads/backup.tar.gz ~/
   ```

4. **Use Tmux for Persistent Sessions**
   ```bash
   tmux new -s hacking
   # Detach: Ctrl+B then D
   # Reattach: tmux attach -t hacking
   ```

5. **Monitor System Resources**
   ```bash
   htop  # Interactive process viewer
   ```

---

## Useful Aliases

Add these to `~/.bashrc` for convenience:

```bash
cat >> ~/.bashrc << 'EOF'

# Aliases
alias ll='ls -lah'
alias update='pkg update && pkg upgrade'
alias kali='proot-distro login kali'
alias tools='cd ~/hacking-tools'
alias scan='nmap -sn'
alias myip='curl ifconfig.me'

# Custom prompt
PS1='\[\e[1;32m\][\u@\h \W]\$\[\e[0m\] '

# Welcome message
clear
figlet "Termux Hacking" | lolcat
echo "Type 'kali' to start Kali Linux"
echo "Type 'tools' to go to hacking tools directory"
echo ""

EOF

# Apply changes
source ~/.bashrc
```

---

## Next Steps

1. **Learn the Basics**
   - Practice Linux commands
   - Understand networking fundamentals
   - Study ethical hacking methodology

2. **Set Up Practice Environment**
   - Install vulnerable VMs (Metasploitable, DVWA)
   - Use online labs (HackTheBox, TryHackMe)
   - Practice on authorized targets only

3. **Expand Your Toolkit**
   - Explore Kali tools systematically
   - Learn scripting (Python, Bash)
   - Study exploit development

4. **Stay Legal**
   - Get proper certifications (CEH, OSCP)
   - Only test systems you own or have written permission to test
   - Understand local cybersecurity laws

---

## Additional Resources

- **Termux Wiki**: https://wiki.termux.com
- **Kali Documentation**: https://www.kali.org/docs/
- **Metasploit Unleashed**: https://www.metasploitunleashed.com/
- **OWASP**: https://owasp.org/
- **HackTheBox**: https://www.hackthebox.eu/
- **TryHackMe**: https://tryhackme.com/

---

## Support & Community

- **Termux Reddit**: r/termux
- **Kali Forums**: https://forums.kali.org/
- **Discord Communities**: Search for ethical hacking servers

---

**Remember**: With great power comes great responsibility. Use these tools ethically and legally!

Happy Hacking! 🔐
