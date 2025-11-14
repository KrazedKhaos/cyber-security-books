#!/data/data/com.termux/files/usr/bin/bash

# Advanced Tool Installer for Termux
# Install additional hacking tools on demand

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_menu() {
    clear
    echo -e "${GREEN}"
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║          TERMUX HACKING TOOLS INSTALLER                    ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
    echo ""
    echo "Select tools to install:"
    echo ""
    echo "  1) Metasploit Framework"
    echo "  2) Social Engineering Toolkit (SET)"
    echo "  3) Nikto Web Scanner"
    echo "  4) theHarvester (OSINT)"
    echo "  5) Aircrack-ng Suite"
    echo "  6) John the Ripper"
    echo "  7) Wireshark (tshark)"
    echo "  8) Beef-XSS Framework"
    echo "  9) Wfuzz"
    echo " 10) Gobuster"
    echo " 11) Dirsearch"
    echo " 12) Recon-ng"
    echo " 13) Spiderfoot"
    echo " 14) Maltego (CLI)"
    echo " 15) Nmap Automator"
    echo " 16) Install ALL tools"
    echo "  0) Exit"
    echo ""
    echo -n "Enter your choice: "
}

install_metasploit() {
    echo -e "${BLUE}[*]${NC} Installing Metasploit Framework..."
    cd ~/hacking-tools
    curl https://raw.githubusercontent.com/rapid7/metasploit-omnibus/master/config/templates/metasploit-framework-wrappers/msfupdate.erb > msfinstall
    chmod 755 msfinstall
    ./msfinstall
    echo -e "${GREEN}[✓]${NC} Metasploit installed. Run with: msfconsole"
}

install_set() {
    echo -e "${BLUE}[*]${NC} Installing Social Engineering Toolkit..."
    cd ~/hacking-tools
    git clone https://github.com/trustedsec/social-engineer-toolkit/ setoolkit/
    cd setoolkit
    pip install -r requirements.txt
    echo -e "${GREEN}[✓]${NC} SET installed. Run with: cd ~/hacking-tools/setoolkit && python setoolkit.py"
}

install_nikto() {
    echo -e "${BLUE}[*]${NC} Installing Nikto..."
    cd ~/hacking-tools
    git clone https://github.com/sullo/nikto
    cd nikto/program
    chmod +x nikto.pl
    echo -e "${GREEN}[✓]${NC} Nikto installed. Run with: cd ~/hacking-tools/nikto/program && ./nikto.pl"
}

install_theharvester() {
    echo -e "${BLUE}[*]${NC} Installing theHarvester..."
    pip install theHarvester
    echo -e "${GREEN}[✓]${NC} theHarvester installed. Run with: theHarvester"
}

install_aircrack() {
    echo -e "${BLUE}[*]${NC} Installing Aircrack-ng..."
    pkg install -y aircrack-ng
    echo -e "${GREEN}[✓]${NC} Aircrack-ng installed. Run with: aircrack-ng"
}

install_john() {
    echo -e "${BLUE}[*]${NC} Installing John the Ripper..."
    pkg install -y john
    echo -e "${GREEN}[✓]${NC} John installed. Run with: john"
}

install_tshark() {
    echo -e "${BLUE}[*]${NC} Installing Wireshark (tshark)..."
    pkg install -y tshark
    echo -e "${GREEN}[✓]${NC} tshark installed. Run with: tshark"
}

install_beef() {
    echo -e "${BLUE}[*]${NC} Installing BeEF-XSS..."
    cd ~/hacking-tools
    git clone https://github.com/beefproject/beef
    cd beef
    gem install bundler
    bundle install
    echo -e "${GREEN}[✓]${NC} BeEF installed. Run with: cd ~/hacking-tools/beef && ./beef"
}

install_wfuzz() {
    echo -e "${BLUE}[*]${NC} Installing Wfuzz..."
    pip install wfuzz
    echo -e "${GREEN}[✓]${NC} Wfuzz installed. Run with: wfuzz"
}

install_gobuster() {
    echo -e "${BLUE}[*]${NC} Installing Gobuster..."
    pkg install -y golang
    go install github.com/OJ/gobuster/v3@latest
    echo -e "${GREEN}[✓]${NC} Gobuster installed. Run with: ~/go/bin/gobuster"
}

install_dirsearch() {
    echo -e "${BLUE}[*]${NC} Installing Dirsearch..."
    cd ~/hacking-tools
    git clone https://github.com/maurosoria/dirsearch.git
    cd dirsearch
    pip install -r requirements.txt
    echo -e "${GREEN}[✓]${NC} Dirsearch installed. Run with: cd ~/hacking-tools/dirsearch && python3 dirsearch.py"
}

install_reconng() {
    echo -e "${BLUE}[*]${NC} Installing Recon-ng..."
    cd ~/hacking-tools
    git clone https://github.com/lanmaster53/recon-ng.git
    cd recon-ng
    pip install -r REQUIREMENTS
    echo -e "${GREEN}[✓]${NC} Recon-ng installed. Run with: cd ~/hacking-tools/recon-ng && python3 recon-ng"
}

install_spiderfoot() {
    echo -e "${BLUE}[*]${NC} Installing Spiderfoot..."
    cd ~/hacking-tools
    git clone https://github.com/smicallef/spiderfoot.git
    cd spiderfoot
    pip install -r requirements.txt
    echo -e "${GREEN}[✓]${NC} Spiderfoot installed. Run with: cd ~/hacking-tools/spiderfoot && python3 sf.py"
}

install_maltego() {
    echo -e "${BLUE}[*]${NC} Installing Maltego Transform Tools..."
    pip install maltego-trx
    echo -e "${GREEN}[✓]${NC} Maltego tools installed"
}

install_nmap_automator() {
    echo -e "${BLUE}[*]${NC} Installing Nmap Automator..."
    cd ~/hacking-tools
    git clone https://github.com/21y4d/nmapAutomator.git
    cd nmapAutomator
    chmod +x nmapAutomator.sh
    echo -e "${GREEN}[✓]${NC} Nmap Automator installed. Run with: cd ~/hacking-tools/nmapAutomator && ./nmapAutomator.sh"
}

install_all() {
    echo -e "${YELLOW}[!]${NC} Installing ALL tools. This will take a long time..."
    read -p "Continue? (y/n): " confirm
    if [[ $confirm == "y" || $confirm == "Y" ]]; then
        install_metasploit
        install_set
        install_nikto
        install_theharvester
        install_aircrack
        install_john
        install_tshark
        install_beef
        install_wfuzz
        install_gobuster
        install_dirsearch
        install_reconng
        install_spiderfoot
        install_maltego
        install_nmap_automator
        echo -e "${GREEN}[✓]${NC} All tools installed!"
    fi
}

# Main loop
while true; do
    print_menu
    read choice
    
    case $choice in
        1) install_metasploit ;;
        2) install_set ;;
        3) install_nikto ;;
        4) install_theharvester ;;
        5) install_aircrack ;;
        6) install_john ;;
        7) install_tshark ;;
        8) install_beef ;;
        9) install_wfuzz ;;
        10) install_gobuster ;;
        11) install_dirsearch ;;
        12) install_reconng ;;
        13) install_spiderfoot ;;
        14) install_maltego ;;
        15) install_nmap_automator ;;
        16) install_all ;;
        0) echo "Exiting..."; exit 0 ;;
        *) echo -e "${RED}[✗]${NC} Invalid choice" ;;
    esac
    
    echo ""
    read -p "Press Enter to continue..."
done
