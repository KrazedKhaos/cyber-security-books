#!/data/data/com.termux/files/usr/bin/bash

# Termux Quick Setup Script for Infinix Hot 60i
# This script automates the initial setup process

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[*]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[✓]${NC} $1"
}

print_error() {
    echo -e "${RED}[✗]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

# Banner
clear
echo -e "${GREEN}"
cat << "EOF"
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║     TERMUX HACKING ENVIRONMENT SETUP                       ║
║     For Infinix Hot 60i                                    ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
EOF
echo -e "${NC}"

print_warning "This script will set up your Termux environment for ethical hacking"
print_warning "Estimated time: 30-60 minutes depending on your internet speed"
echo ""
read -p "Press Enter to continue or Ctrl+C to cancel..."

# Step 1: Storage Setup
print_status "Step 1/10: Setting up storage access..."
if [ ! -d "$HOME/storage" ]; then
    termux-setup-storage
    sleep 3
    print_success "Storage access configured"
else
    print_success "Storage already configured"
fi

# Step 2: Create Directory Structure
print_status "Step 2/10: Creating directory structure..."
mkdir -p ~/hacking-tools
mkdir -p ~/scripts
mkdir -p ~/wordlists
mkdir -p ~/projects
mkdir -p ~/.shortcuts
mkdir -p ~/.termux/boot
mkdir -p ~/.termux/tasker
print_success "Directories created"

# Step 3: Update System
print_status "Step 3/10: Updating package repositories..."
pkg update -y
print_success "Package lists updated"

print_status "Upgrading installed packages..."
pkg upgrade -y
print_success "Packages upgraded"

# Step 4: Install Essential Packages
print_status "Step 4/10: Installing essential packages (this may take a while)..."

ESSENTIAL_PACKAGES=(
    "wget"
    "curl"
    "git"
    "nano"
    "vim"
    "openssh"
    "python"
    "nodejs"
    "ruby"
    "nmap"
    "netcat-openbsd"
    "dnsutils"
    "whois"
    "traceroute"
    "zip"
    "unzip"
    "tar"
    "htop"
    "tmux"
    "screen"
    "termux-api"
    "proot-distro"
    "clang"
    "make"
    "figlet"
    "toilet"
    "neofetch"
)

for package in "${ESSENTIAL_PACKAGES[@]}"; do
    print_status "Installing $package..."
    pkg install -y "$package" 2>/dev/null || print_warning "Failed to install $package (may not be available)"
done

print_success "Essential packages installed"

# Step 5: Install Python Tools
print_status "Step 5/10: Installing Python security tools..."
pip install --upgrade pip
pip install requests beautifulsoup4 pycryptodome paramiko
print_success "Python tools installed"

# Step 6: Install Kali Linux
print_status "Step 6/10: Installing Kali Linux (this will take 15-30 minutes)..."
print_warning "This is a large download. Make sure you have stable internet connection."
read -p "Install Kali Linux now? (y/n): " install_kali

if [[ $install_kali == "y" || $install_kali == "Y" ]]; then
    proot-distro install kali
    print_success "Kali Linux installed"
    
    print_status "Updating Kali Linux..."
    proot-distro login kali -- apt update
    print_success "Kali Linux updated"
else
    print_warning "Skipping Kali Linux installation"
fi

# Step 7: Install Hacking Tools
print_status "Step 7/10: Installing hacking tools..."

# Hydra
print_status "Installing Hydra..."
pkg install -y hydra 2>/dev/null || print_warning "Hydra installation failed"

# SQLMap
print_status "Installing SQLMap..."
cd ~/hacking-tools
if [ ! -d "sqlmap-dev" ]; then
    git clone --depth 1 https://github.com/sqlmapproject/sqlmap.git sqlmap-dev
    print_success "SQLMap installed"
else
    print_success "SQLMap already installed"
fi

# Sublist3r
print_status "Installing Sublist3r..."
cd ~/hacking-tools
if [ ! -d "Sublist3r" ]; then
    git clone https://github.com/aboul3la/Sublist3r.git
    cd Sublist3r
    pip install -r requirements.txt
    print_success "Sublist3r installed"
else
    print_success "Sublist3r already installed"
fi

# Sherlock
print_status "Installing Sherlock..."
cd ~/hacking-tools
if [ ! -d "sherlock" ]; then
    git clone https://github.com/sherlock-project/sherlock.git
    cd sherlock
    pip install -r requirements.txt
    print_success "Sherlock installed"
else
    print_success "Sherlock already installed"
fi

cd ~

# Step 8: Download Wordlists
print_status "Step 8/10: Downloading wordlists..."
read -p "Download SecLists wordlists? (Large download ~500MB) (y/n): " download_wordlists

if [[ $download_wordlists == "y" || $download_wordlists == "Y" ]]; then
    cd ~/wordlists
    if [ ! -d "SecLists" ]; then
        git clone --depth 1 https://github.com/danielmiessler/SecLists.git
        print_success "SecLists downloaded"
    else
        print_success "SecLists already exists"
    fi
else
    print_warning "Skipping wordlists download"
fi

cd ~

# Step 9: Create Widget Scripts
print_status "Step 9/10: Creating Termux widget scripts..."

# Start Kali script
cat > ~/.shortcuts/start-kali.sh << 'EOFSCRIPT'
#!/data/data/com.termux/files/usr/bin/bash
figlet "Kali Linux" 2>/dev/null || echo "=== Kali Linux ==="
echo "Starting Kali NetHunter..."
proot-distro login kali
EOFSCRIPT

# Network scan script
cat > ~/.shortcuts/network-scan.sh << 'EOFSCRIPT'
#!/data/data/com.termux/files/usr/bin/bash
figlet "Network Scan" 2>/dev/null || echo "=== Network Scan ==="
echo "Scanning local network..."
ip route | grep default
read -p "Enter network to scan (e.g., 192.168.1.0/24): " network
nmap -sn $network
EOFSCRIPT

# System info script
cat > ~/.shortcuts/system-info.sh << 'EOFSCRIPT'
#!/data/data/com.termux/files/usr/bin/bash
clear
figlet "System Info" 2>/dev/null || echo "=== System Info ==="
echo ""
neofetch 2>/dev/null || uname -a
echo ""
echo "=== Storage ==="
df -h | grep -E "Filesystem|/data"
echo ""
echo "=== Memory ==="
free -h 2>/dev/null || cat /proc/meminfo | grep -E "MemTotal|MemFree"
EOFSCRIPT

# Update script
cat > ~/.shortcuts/update-all.sh << 'EOFSCRIPT'
#!/data/data/com.termux/files/usr/bin/bash
figlet "Update System" 2>/dev/null || echo "=== Update System ==="
echo "Updating Termux packages..."
pkg update -y && pkg upgrade -y
echo ""
echo "Update complete!"
EOFSCRIPT

chmod +x ~/.shortcuts/*.sh
print_success "Widget scripts created"

# Step 10: Configure Shell
print_status "Step 10/10: Configuring shell environment..."

# Backup existing bashrc
if [ -f ~/.bashrc ]; then
    cp ~/.bashrc ~/.bashrc.backup
fi

# Add aliases and customizations
cat >> ~/.bashrc << 'EOFBASHRC'

# Custom Aliases
alias ll='ls -lah'
alias update='pkg update && pkg upgrade'
alias kali='proot-distro login kali'
alias tools='cd ~/hacking-tools'
alias scan='nmap -sn'
alias myip='curl -s ifconfig.me'
alias ports='nmap -p-'

# Custom prompt
PS1='\[\e[1;32m\][\u@termux \W]\$\[\e[0m\] '

# Welcome message
if [ -f /data/data/com.termux/files/usr/bin/figlet ]; then
    clear
    figlet "Termux Hacking" 2>/dev/null
    echo ""
fi
echo "Welcome to Termux Hacking Environment"
echo "======================================"
echo ""
echo "Quick Commands:"
echo "  kali    - Start Kali Linux"
echo "  tools   - Go to hacking tools directory"
echo "  update  - Update all packages"
echo "  myip    - Show your public IP"
echo ""

EOFBASHRC

print_success "Shell configured"

# Final Summary
echo ""
echo -e "${GREEN}"
cat << "EOF"
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║     SETUP COMPLETE!                                        ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
EOF
echo -e "${NC}"

print_success "Termux hacking environment is ready!"
echo ""
echo "Next Steps:"
echo "1. Restart Termux to apply all changes"
echo "2. Add Termux:Widget to your home screen"
echo "3. Type 'kali' to start Kali Linux"
echo "4. Read TERMUX_SETUP_GUIDE.md for detailed information"
echo ""
print_warning "Remember: Only use these tools for authorized testing!"
echo ""
read -p "Press Enter to restart Termux..."
exit
