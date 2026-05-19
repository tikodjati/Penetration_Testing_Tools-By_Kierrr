import os
import sys
import urllib.parse
import webbrowser
import argparse

# Konfigurasi Warna & Gaya ANSI
RED = '\033[91m'
WHITE = '\033[97m'
CYAN = '\033[96m'
YELLOW = '\033[93m'
GREEN = '\033[92m'
BOLD = '\033[1m'
END = '\033[0m'

class KierrrSecDorker:

    def __init__(self, domain):
        # Membersihkan input domain
        self.domain = domain.replace("https://", "").replace("http://", "").replace("www.", "").split('/')[0]

    def clear_screen(self):
        """Membersihkan layar terminal sesuai OS"""
        os.system('clear' if os.name == 'posix' else 'cls')

    def pause(self):
        input(WHITE + f'\n ── [{GREEN}Tekan Enter untuk Kembali{WHITE}] ── ' + END)

    def display_dork_info(self, name, query):
        """Menampilkan detail dork dengan format kotak yang rapi"""
        self.clear_screen()
        self.banner()
        print(CYAN + BOLD + " ┌────────────────────────────────────────────────────────────┐" + END)
        print(CYAN + BOLD + " │                     EKSEKUSI GOOGLE DORK                   │" + END)
        print(CYAN + BOLD + " ├────────────────────────────────────────────────────────────┤" + END)
        print(WHITE + f"  • Kategori : {YELLOW}{name}" + END)
        print(WHITE + f"  • Target   : {YELLOW}{self.domain}" + END)
        print(WHITE + f"  • Query    : {CYAN}{query[:50]}..." if len(query) > 53 else WHITE + f"  • Query    : {CYAN}{query}" + END)
        print(CYAN + BOLD + " └────────────────────────────────────────────────────────────┘" + END)
        print(GREEN + f"\n [*] Mengalihkan dan membuka browser Anda..." + END)

    def launch_browser(self, query):
        # Melakukan URL encoding pada query dork
        encoded_query = urllib.parse.quote(query)
        url = f"https://www.google.com/search?q={encoded_query}"
        webbrowser.open(url)

    def banner(self):
        print(RED + BOLD + r'''
██╗  ██╗██╗███████╗██████╗ ██████╗ ██████╗     ███████╗███████╗ ██████╗
██║ ██╔╝██║██╔════╝██╔══██╗██╔══██╗██╔══██╗    ██╔════╝██╔════╝██╔════╝
█████╔╝ ██║█████╗  ██████╔╝██████╔╝██████╔╝    ███████╗█████╗  ██║
██╔═██╗ ██║██╔══╝  ██╔══██╗██╔══██╗██╔══██╗    ╚════██║██╔══╝  ██║
██║  ██╗██║███████╗██║  ██║██║  ██║██║  ██║    ███████║███████╗╚██████╗
╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝    ╚══════╝╚══════╝ ╚═════╝
''' + END)
        print(CYAN + BOLD + '             >>> MULTI-LEVEL DORKING FRAMEWORK <<<' + END)
        print(WHITE + f'   [ Target: {YELLOW}{self.domain}{WHITE} ] ────────────── [ Author: {RED}Kierrr{WHITE} ]\n' + END)

    def get_structured_dorks(self):
        return {
            "1": {
                "name": "File Reconnaissance",
                "subs": {
                    "1": {"name": "Log Files (.log, .err)", "q": f"site:{self.domain} ext:err | ext:txt | ext:json | ext:xml | ext:gnmap | ext:csv | ext:env | ext:conf | ext:config | ext:sql | ext:db | ext:sqlite | ext:dump | ext:bak | ext:old | ext:save | ext:swp | ext:git | ext:ssh | ext:htaccess | ext:py | ext:go | ext:yaml | ext:html | ext:pdf | ext:md | ext:log | ext:out | ext:syslog | ext:history | ext:slow | ext:audit | ext:trace | ext:event"},
                    "2": {"name": "Database Dumps (.sql, .db)", "q": f"site:{self.domain} ext:sql | ext:db | ext:sqlite | ext:sqlite3 | ext:accdb | ext:dmp | ext:dbf | ext:mdb | ext:dump | ext:myd | ext:myi | ext:frm | ext:ibd | ext:mdf | ext:ldf | ext:ora | ext:nsf | ext:fdb | ext:bson | ext:parquet | ext:avro | ext:sql.gz | ext:sql.tar | ext:sql.zip"},
                    "3": {"name": "Backup Archives (.zip, .bak)", "q": f"site:{self.domain} ext:zip | ext:bak | ext:old | ext:swp | ext:rar | ext:7z | ext:tar | ext:gz | ext:tar.gz | ext:tgz | ext:bz2 | ext:tar.bz2 | ext:xz | ext:backup | ext:arc | ext:tmp | ext:temp"},
                    "4": {"name": "Office Documents (PDF, Word)", "q": f"site:{self.domain} ext:pdf | ext:docx | ext:xlsx | ext:pptx | ext:doc | ext:xls | ext:ppt | ext:rtf"}
                }
            },
            "2": {
                "name": "Configuration & Environment",
                "subs": {
                    "1": {"name": "Environment Files (.env)", "q": f"site:{self.domain} ext:env | ext:yml | ext:yaml | ext:conf | ext:config | ext:properties | intext:DB_PASSWORD | intext:DB_USER | intext:SECRET_KEY | intext:API_KEY"},
                    "2": {"name": "Cloud & SSH Configs (.pem, .key)", "q": f"site:{self.domain} inurl:.aws | inurl:.ssh | inurl:.kube | ext:pem | ext:key | ext:pub | ext:ppk | intext:id_rsa | intext:id_dsa"},
                    "3": {"name": "Web/Server Configs", "q": f"site:{self.domain} filename:web.config | filename:php.ini | filename:Dockerfile | filename:nginx.conf | filename:.htaccess | filename:docker-compose.yml"}
                }
            },
            "3": {
                "name": "Vulnerability Discovery",
                "subs": {
                    "1": {"name": "Directory Listing (Index of)", "q": f"site:{self.domain} intitle:\"index of\" | intitle:\"index of\" \"backup\" | intitle:\"index of\" \"admin\" | intitle:\"index of\" \".git\""},
                    "2": {"name": "General Info & Debug Leaks", "q": f"site:{self.domain} (ext:php intitle:phpinfo | inurl:info.php | inurl:server-status | intext:\"DEBUG = True\" | inurl:/swagger-ui)"},
                    "3": {"name": "Database Error Messages", "q": f"site:{self.domain} (intext:\"sql syntax near\" | intext:\"mysql_fetch_array\" | intext:\"PostgreSQL query failed\" | intext:\"Stack Trace\" | intext:\"Fatal error\")"},
                    "4": {"name": "CMS & Framework Vulnerabilities", "q": f"site:{self.domain} (inurl:wp-config.php.bak | inurl:/.git/ | inurl:/storage/logs/ | filename:wp-config.php | filename:.env)"}
                }
            },
            "4": {
                "name": "Access & Social Recon",
                "subs": {
                    "1": {"name": "Admin/Login Portals", "q": f"site:{self.domain} (inurl:admin | inurl:login | inurl:dashboard | inurl:signin | inurl:controlpanel | inurl:wp-login | intitle:\"login\" | intitle:\"admin\")"},
                    "2": {"name": "CPanel / Webmail / Management", "q": f"site:{self.domain} (inurl:2083 | inurl:2087 | inurl:2096 | inurl:cpanel | inurl:webmail | inurl:phpmyadmin | inurl:plesk)"},
                    "3": {"name": "Social Recon & Intelligence", "q": f"(site:linkedin.com/in/ | site:github.com) \"{self.domain}\" | intext:\"@{self.domain}\""},
                    "4": {"name": "Public Discussions & Pastes", "q": f"(site:reddit.com | site:pastebin.com) \"{self.domain}\""}
                }
            }
        }

    def start(self):
        dork_tree = self.get_structured_dorks()

        while True:
            self.clear_screen()
            self.banner()
            
            # Membuat Menu Utama Terstruktur
            print(CYAN + BOLD + " ┌────────────────────────────────────────────────────────────┐" + END)
            print(CYAN + BOLD + " │                     MENU KATEGORI UTAMA                    │" + END)
            print(CYAN + BOLD + " ├────────────────────────────────────────────────────────────┤" + END)
            for key in sorted(dork_tree.keys()):
                print(WHITE + f"   [{YELLOW}{key}{WHITE}] {dork_tree[key]['name']}")
            print(CYAN + BOLD + " ├────────────────────────────────────────────────────────────┤" + END)
            print(WHITE + f"   [{RED}0{WHITE}] Keluar Aplikasi" + END)
            print(CYAN + BOLD + " └────────────────────────────────────────────────────────────┘" + END)

            choice = input(f'\n {BOLD}{GREEN}KierrrSec{END} > ').strip()

            if choice == '0':
                print(RED + BOLD + "\n [!] Mematikan framework. Happy Hunting!" + END)
                break

            if choice in dork_tree:
                while True:
                    self.clear_screen()
                    self.banner()
                    category = dork_tree[choice]
                    
                    # Membuat Sub-Menu Terstruktur
                    print(CYAN + BOLD + " ┌────────────────────────────────────────────────────────────┐" + END)
                    print(CYAN + BOLD + f"  KATEGORI: {category['name'].upper()}" + END)
                    print(CYAN + BOLD + " ├────────────────────────────────────────────────────────────┤" + END)
                    
                    subs = category['subs']
                    for s_key in sorted(subs.keys()):
                        print(WHITE + f"   [{YELLOW}{s_key}{WHITE}] {subs[s_key]['name']}")
                    print(CYAN + BOLD + " ├────────────────────────────────────────────────────────────┤" + END)
                    print(WHITE + f"   [{RED}0{WHITE}] Kembali ke Menu Utama" + END)
                    print(CYAN + BOLD + " └────────────────────────────────────────────────────────────┘" + END)

                    sub_choice = input(f'\n {BOLD}{GREEN}KierrrSec{WHITE}({category["name"]}){END} > ').strip()

                    if sub_choice == '0':
                        break
                    
                    if sub_choice in subs:
                        selected_dork = subs[sub_choice]
                        # Tampilkan info ringkas eksekusi
                        self.display_dork_info(selected_dork['name'], selected_dork['q'])
                        # Jalankan Browser
                        self.launch_browser(selected_dork['q'])
                        self.pause()
                    else:
                        print(RED + "\n [-] Error: Pilihan sub-menu tidak ditemukan!" + END)
                        self.pause()
            else:
                if choice != "":
                    print(RED + "\n [-] Error: Kategori tidak valid!" + END)
                    self.pause()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Kierrr Sec Dorking Framework')
    parser.add_argument('-t', '--target', required=True, help='Target Domain (e.g., target.com)')
    args = parser.parse_args()

    try:
        app = KierrrSecDorker(args.target)
        app.start()
    except KeyboardInterrupt:
        print(RED + BOLD + "\n\n [!] Aplikasi dihentikan paksa oleh pengguna." + END)
        sys.exit(0)