#!/usr/bin/env python3

import subprocess
import argparse
import re
import os
import sys

RED = '\033[91m'
WHITE = '\033[97m'
END = '\033[0m'


class RPCScanTool:

    def __init__(self, target):
        self.target = target

    def run_cmd(self, cmd):
        return subprocess.getoutput(cmd)

    def pause(self):
        input(WHITE + '\n[Press Enter to return menu]' + END)

    # =====================================================
    # BANNER
    # =====================================================
    def banner(self):
        os.system('clear')

        print(RED + r'''
██╗  ██╗██╗███████╗██████╗ ██████╗ ██████╗     ███████╗███████╗ ██████╗
██║ ██╔╝██║██╔════╝██╔══██╗██╔══██╗██╔══██╗    ██╔════╝██╔════╝██╔════╝
█████╔╝ ██║█████╗  ██████╔╝██████╔╝██████╔╝    ███████╗█████╗  ██║
██╔═██╗ ██║██╔══╝  ██╔══██╗██╔══██╗██╔══██╗    ╚════██║██╔══╝  ██║
██║  ██╗██║███████╗██║  ██║██║  ██║██║  ██║    ███████║███████╗╚██████╗
╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝    ╚══════╝╚══════╝ ╚═════╝
''' + END)

        print(RED + '              >>> SMB ENUMERATION FRAMEWORK <<<\n' + END)

        print(WHITE + ' [ Kierrr Sec ] Custom Offensive SMB Reconnaissance Framework')
        print(RED + ' ───────────────────────────────────────────────────────────────' + END)

        print(WHITE + '        Crafted & Engineered by Kartiko (Kierrr)')
        print(RED + '        Underground SMB Reconnaissance Development')
        print(WHITE + '        Offensive Enumeration Framework for Red Teaming\n' + END)

        print(WHITE + ' [ Description ]')
        print('   Automated rpcclient & smbclient enumeration toolkit')
        print('   for SMB services, Samba environments, and Windows targets.\n')

        print(WHITE + ' [ Modules ]')
        print('   RID Bruteforce  |  Domain Enumeration')
        print('   Share Recon     |  User Query')
        print('   SMB Permissions |  Full Auto Recon\n')

        print(WHITE + ' [ Target ] ' + RED + f'{self.target}\n' + END)

    # =====================================================
    # [1] RID USER ENUMERATION
    # =====================================================
    def enum_users_bruteforce(self):

        print(RED + "\n╔══════════════════════════════════════╗" + END)
        print(RED + "║       RID USER ENUMERATION           ║" + END)
        print(RED + "╚══════════════════════════════════════╝\n" + END)

        cmd = f'rpcclient -U "" -N {self.target} -c "querydispinfo"'
        output = self.run_cmd(cmd)

        lines = output.splitlines()
        found = False

        for line in lines:

            if "RID:" in line and "Account:" in line:

                rid = re.search(r'RID:\s*(0x[0-9a-fA-F]+)', line)
                user = re.search(r'Account:\s*([^\s]+)', line)

                if rid and user:

                    print(WHITE + f' [+] Username   : {user.group(1)}')
                    print(f' [+] RID        : {rid.group(1)}')
                    print(f' [+] Group RID  : 0x201\n' + END)

                    found = True

        if not found:
            print("[-] No users enumerated.\n")

        self.pause()

    # =====================================================
    # [2] SERVER INFORMATION
    # =====================================================
    def server_info(self):

        print(RED + "\n╔══════════════════════════════════════╗" + END)
        print(RED + "║         SERVER INFORMATION           ║" + END)
        print(RED + "╚══════════════════════════════════════╝\n" + END)

        cmd = f'rpcclient -U "" -N {self.target} -c "srvinfo"'
        output = self.run_cmd(cmd)

        server = re.search(r'^(.*?)\s+Wk', output, re.MULTILINE)
        platform = re.search(r'platform_id\s+:\s+(.*)', output)
        version = re.search(r'os version\s+:\s+(.*)', output)
        stype = re.search(r'server type\s+:\s+(.*)', output)

        print(WHITE + f' [+] Target        : {self.target}')
        print(f' [+] Server Name   : {server.group(1).strip() if server else "Unknown"}')
        print(f' [+] Platform ID   : {platform.group(1).strip() if platform else "Unknown"}')
        print(f' [+] OS Version    : {version.group(1).strip() if version else "Unknown"}')
        print(f' [+] Server Type   : {stype.group(1).strip() if stype else "Unknown"}\n' + END)

        self.pause()

    # =====================================================
    # [3] DOMAIN ENUMERATION
    # =====================================================
    def enum_domains(self):

        print(RED + "\n╔══════════════════════════════════════╗" + END)
        print(RED + "║         DOMAIN ENUMERATION           ║" + END)
        print(RED + "╚══════════════════════════════════════╝\n" + END)

        print(self.run_cmd(
            f'rpcclient -U "" -N {self.target} -c "enumdomains"'
        ))

        print(self.run_cmd(
            f'rpcclient -U "" -N {self.target} -c "querydominfo"'
        ))

        self.pause()

    # =====================================================
    # [4] SMB SHARE ENUM
    # =====================================================
    def share_enum(self):

        print(RED + "\n╔══════════════════════════════════════╗" + END)
        print(RED + "║           SMB SHARE ENUM             ║" + END)
        print(RED + "╚══════════════════════════════════════╝\n" + END)

        output = self.run_cmd(
            f'rpcclient -U "" -N {self.target} -c "netshareenumall"'
        )

        shares = re.findall(
            r'netname: (.*?)\n\s+remark: (.*?)\n\s+path:\s+(.*?)\n',
            output,
            re.DOTALL
        )

        if not shares:
            print("[-] No shares found.\n")
            self.pause()
            return

        for share, remark, path in shares:

            print(WHITE + f' [+] Share Name : {share}')
            print(f' [+] Remark     : {remark}')
            print(f' [+] Path       : {path}\n' + END)

        self.pause()

    # =====================================================
    # [5] SHARE PERMISSION CHECK
    # =====================================================
    def share_permission_check(self):

        print(RED + "\n╔══════════════════════════════════════╗" + END)
        print(RED + "║        SHARE PERMISSION CHECK        ║" + END)
        print(RED + "╚══════════════════════════════════════╝\n" + END)

        cmd = f'smbclient -N -L //{self.target}'
        output = self.run_cmd(cmd)

        shares = []

        for line in output.splitlines():

            m = re.match(r'^\s*([A-Za-z0-9\$\-_]+)\s+Disk', line)

            if m:
                shares.append(m.group(1))

        if not shares:
            print("[-] No shares found.\n")
            self.pause()
            return

        for share in shares:

            print(RED + f"[+] Testing Share: {share}" + END)

            result = self.run_cmd(
                f'smbclient -N //{self.target}/{share} -c "ls"'
            )

            print(result)
            print('-' * 60)

        self.pause()

    # =====================================================
    # [6] DOMAIN USER ENUM
    # =====================================================
    def enum_domain_users(self):

        print(RED + "\n╔══════════════════════════════════════╗" + END)
        print(RED + "║          DOMAIN USER ENUM            ║" + END)
        print(RED + "╚══════════════════════════════════════╝\n" + END)

        output = self.run_cmd(
            f'rpcclient -U "" -N {self.target} -c "enumdomusers"'
        )

        users = re.findall(r'user:\[(.*?)\]\s+rid:\[(.*?)\]', output)

        if not users:
            print("[-] No users found.\n")
            self.pause()
            return

        for user, rid in users:

            print(WHITE + f' [+] Username : {user}')
            print(f' [+] RID      : {rid}\n' + END)

        self.pause()

    # =====================================================
    # [7] DEEP QUERY USERS
    # =====================================================
    def deep_query_users(self):

        print(RED + "\n╔══════════════════════════════════════╗" + END)
        print(RED + "║         DEEP USER QUERY              ║" + END)
        print(RED + "╚══════════════════════════════════════╝\n" + END)

        output = self.run_cmd(
            f'rpcclient -U "" -N {self.target} -c "enumdomusers"'
        )

        rids = re.findall(r'rid:\[(0x[0-9a-fA-F]+)\]', output)

        if not rids:
            print("[-] No user RIDs found.\n")
            self.pause()
            return

        for rid in rids:

            print(RED + f"[+] Querying RID {rid}" + END)

            result = self.run_cmd(
                f'rpcclient -U "" -N {self.target} -c "queryuser {rid}"'
            )

            print(result)
            print('-' * 70)

        self.pause()

    # =====================================================
    # [8] FULL AUTO RECON
    # =====================================================
    def full_auto_recon(self):

        self.server_info()
        self.enum_domains()
        self.share_enum()
        self.enum_users_bruteforce()
        self.enum_domain_users()
        self.deep_query_users()
        self.share_permission_check()

    # =====================================================
    # MENU
    # =====================================================
    def menu(self):

        while True:

            self.banner()

            print(RED + '''
╔══════════════════════════════════════════════╗
║              Kierrr Sec MODULES              ║
╚══════════════════════════════════════════════╝

[1] Enumerasi User Bruteforce RID
[2] Server Information
[3] Domain Enumeration
[4] Share Enumeration
[5] Share Detailed Permission Check
[6] Enum Domain Users
[7] Deep Query All Domain Users
[8] Full Auto Recon
[0] Exit
''' + END)

            choice = input('KierrrSec> ').strip()

            if choice == '1':
                self.enum_users_bruteforce()

            elif choice == '2':
                self.server_info()

            elif choice == '3':
                self.enum_domains()

            elif choice == '4':
                self.share_enum()

            elif choice == '5':
                self.share_permission_check()

            elif choice == '6':
                self.enum_domain_users()

            elif choice == '7':
                self.deep_query_users()

            elif choice == '8':
                self.full_auto_recon()

            elif choice == '0':
                print('Exiting Kierrr Sec...')
                break

            else:
                print('Invalid choice.')
                self.pause()


# =====================================================
# MAIN
# =====================================================
def main():

    parser = argparse.ArgumentParser(
        description='Kierrr Sec SMB Enumeration Tool'
    )

    parser.add_argument(
        '-t',
        '--target',
        required=True,
        help='Target IP Address'
    )

    args = parser.parse_args()

    scanner = RPCScanTool(args.target)
    scanner.menu()


if __name__ == '__main__':
    main()