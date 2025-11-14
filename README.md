# Termux Hacking Setup for Infinix Hot 60i

Complete guide and scripts to transform your Infinix Hot 60i into a mobile penetration testing platform.

## 📋 What's Included

1. **TERMUX_SETUP_GUIDE.md** - Comprehensive step-by-step setup guide
2. **quick-setup.sh** - Automated setup script
3. **tool-installer.sh** - Interactive tool installer

## 🚀 Quick Start

### Method 1: Automated Setup (Recommended)

1. **Download this repository to your phone**
   ```bash
   # In Termux, run:
   pkg install git -y
   cd ~
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Run the quick setup script**
   ```bash
   chmod +x quick-setup.sh
   ./quick-setup.sh
   ```

3. **Follow the on-screen prompts**
   - The script will guide you through the entire setup
   - Estimated time: 30-60 minutes

### Method 2: Manual Setup

1. **Read the comprehensive guide**
   ```bash
   # Open the guide in Termux
   cat TERMUX_SETUP_GUIDE.md | less
   
   # Or copy to your phone's storage to read in a text editor
   cp TERMUX_SETUP_GUIDE.md ~/storage/downloads/
   ```

2. **Follow each step carefully**
   - The guide covers everything from basic setup to advanced configurations

## 📦 What Gets Installed

### Core Components
- ✅ Termux package manager configured
- ✅ Storage access enabled
- ✅ Essential development tools (Python, Node.js, Ruby, Go)
- ✅ Network utilities (Nmap, Netcat, DNS tools)
- ✅ Kali Linux (via proot-distro)

### Security Tools
- ✅ SQLMap - SQL injection testing
- ✅ Hydra - Password cracking
- ✅ Aircrack-ng - WiFi security
- ✅ Sublist3r - Subdomain enumeration
- ✅ Sherlock - Username OSINT
- ✅ Nmap - Network scanning
- ✅ John the Ripper - Password cracking
- ✅ And many more...

### Automation & Widgets
- ✅ Termux:Widget shortcuts
- ✅ Termux:Boot auto-start scripts
- ✅ Termux:Tasker integration scripts
- ✅ Custom aliases and shell configuration

### GUI Support
- ✅ VNC server for graphical interface
- ✅ XFCE4 desktop environment

## 🛠️ Additional Tools Installation

After the initial setup, you can install more tools:

```bash
chmod +x tool-installer.sh
./tool-installer.sh
```

This interactive menu lets you install:
- Metasploit Framework
- Social Engineering Toolkit (SET)
- Nikto Web Scanner
- BeEF-XSS Framework
- And 10+ more tools

## 📱 Termux Apps You Need

Download these from **F-Droid** (NOT Google Play Store):

1. **Termux** - Main terminal app
2. **Termux:API** - Access Android APIs
3. **Termux:Widget** - Home screen shortcuts
4. **Termux:Boot** - Run scripts on device boot
5. **Termux:Tasker** - Automation integration
6. **Termux:Styling** - Customize appearance (optional)

### Why F-Droid?
Google Play Store versions are outdated and incompatible. Always use F-Droid versions.

**Download F-Droid**: https://f-droid.org/

## 🎯 Quick Commands After Setup

```bash
# Start Kali Linux
kali

# Go to hacking tools directory
tools

# Update all packages
update

# Check your public IP
myip

# Scan local network
scan 192.168.1.0/24

# Run SQLMap
cd ~/hacking-tools/sqlmap-dev
python sqlmap.py -h

# Run Sublist3r
cd ~/hacking-tools/Sublist3r
python sublist3r.py -h

# Run Sherlock
cd ~/hacking-tools/sherlock
python sherlock.py --help
```

## 🔧 Troubleshooting

### Issue: "Permission denied"
```bash
# Re-grant storage permission
termux-setup-storage

# Check Android Settings → Apps → Termux → Permissions
```

### Issue: "Package not found"
```bash
# Change repository mirror
termux-change-repo

# Select "Mirrors by Albatross"
# Then update
pkg update
```

### Issue: "Cannot install Kali"
```bash
# Reinstall proot-distro
pkg reinstall proot-distro

# Try again
proot-distro install kali
```

### Issue: "Out of storage"
```bash
# Check storage usage
du -sh ~/* | sort -h

# Clean caches
pkg clean
rm -rf ~/.cache/*
```

## 📚 Learning Resources

### For Beginners
1. **Linux Basics**
   - Learn basic commands (cd, ls, cat, grep, etc.)
   - Understand file permissions
   - Practice shell scripting

2. **Networking Fundamentals**
   - TCP/IP basics
   - Common ports and protocols
   - How DNS works

3. **Ethical Hacking Methodology**
   - Reconnaissance
   - Scanning & Enumeration
   - Exploitation
   - Post-exploitation
   - Reporting

### Practice Platforms
- **HackTheBox** - https://www.hackthebox.eu/
- **TryHackMe** - https://tryhackme.com/
- **PentesterLab** - https://pentesterlab.com/
- **OverTheWire** - https://overthewire.org/

### Certifications
- **CEH** - Certified Ethical Hacker
- **OSCP** - Offensive Security Certified Professional
- **eJPT** - eLearnSecurity Junior Penetration Tester

## ⚖️ Legal Disclaimer

**IMPORTANT**: This setup is for educational purposes and authorized security testing ONLY.

### Legal Use Cases:
✅ Testing your own systems
✅ Authorized penetration testing with written permission
✅ Educational labs and CTF challenges
✅ Bug bounty programs with proper authorization

### Illegal Activities:
❌ Unauthorized access to systems
❌ Testing without written permission
❌ Malicious hacking
❌ Data theft or destruction

**Consequences**: Unauthorized hacking is a serious crime with severe penalties including:
- Heavy fines
- Imprisonment
- Criminal record
- Civil lawsuits

**Always get written authorization before testing any system you don't own.**

## 🔐 Security Best Practices

1. **Keep Everything Updated**
   ```bash
   pkg update && pkg upgrade
   ```

2. **Use Strong Passwords**
   - Set strong VNC password
   - Set strong SSH password

3. **Backup Regularly**
   ```bash
   tar -czf ~/storage/downloads/termux-backup.tar.gz ~/
   ```

4. **Use Tmux for Persistent Sessions**
   ```bash
   tmux new -s work
   # Detach: Ctrl+B then D
   # Reattach: tmux attach -t work
   ```

5. **Monitor Your System**
   ```bash
   htop  # System resources
   df -h # Disk usage
   ```

## 🤝 Contributing

Found an issue or want to improve this guide?
- Report bugs
- Suggest improvements
- Share your experience

## 📞 Support

### Community Resources
- **Termux Wiki**: https://wiki.termux.com
- **Termux Reddit**: r/termux
- **Kali Forums**: https://forums.kali.org/

### Documentation
- **Termux Docs**: https://termux.dev/
- **Kali Docs**: https://www.kali.org/docs/
- **Metasploit Docs**: https://docs.metasploit.com/

## 🎓 Next Steps

1. **Complete the Setup**
   - Run quick-setup.sh
   - Install additional tools
   - Configure widgets

2. **Learn the Basics**
   - Practice Linux commands
   - Explore Kali tools
   - Read documentation

3. **Start Practicing**
   - Join HackTheBox or TryHackMe
   - Complete beginner challenges
   - Build your skills gradually

4. **Stay Ethical**
   - Only test authorized systems
   - Follow responsible disclosure
   - Respect privacy and laws

## 📝 Notes

- **Battery**: Intensive tasks drain battery quickly. Keep charger handy.
- **Storage**: Kali Linux + tools need ~5-10GB. Ensure sufficient space.
- **Internet**: Initial setup requires stable internet connection.
- **Performance**: Some tools may run slower on mobile hardware.

## 🌟 Tips for Success

1. **Start Small**: Don't try to learn everything at once
2. **Practice Daily**: Consistency is key
3. **Join Communities**: Learn from others
4. **Document Everything**: Keep notes of what you learn
5. **Stay Curious**: Always ask "how does this work?"

---

**Remember**: With great power comes great responsibility. Use these tools ethically and legally!

Happy Hacking! 🔐

---

*Last Updated: November 2025*
*Compatible with: Termux (F-Droid version), Android 7.0+*
*Tested on: Infinix Hot 60i*
