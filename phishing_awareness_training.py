#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║         PHISHING AWARENESS TRAINING MODULE                   ║
║         CodeAlpha Internship - Task 2                        ║
║         Cybersecurity Track                                   ║
╚══════════════════════════════════════════════════════════════╝
"""

import time
import sys
import os
import random

# ─────────────────────────────────────────────
#  COLORS
# ─────────────────────────────────────────────
class C:
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    RESET   = "\033[0m"

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def slow_print(text, delay=0.02):
    for ch in text:
        print(ch, end='', flush=True)
        time.sleep(delay)
    print()

def pause():
    input(f"\n{C.DIM}  Press ENTER to continue...{C.RESET}")

def banner():
    clear()
    print(f"""
{C.CYAN}{C.BOLD}
 ██████╗ ██╗  ██╗██╗███████╗██╗  ██╗██╗███╗   ██╗ ██████╗
 ██╔══██╗██║  ██║██║██╔════╝██║  ██║██║████╗  ██║██╔════╝
 ██████╔╝███████║██║███████╗███████║██║██╔██╗ ██║██║  ███╗
 ██╔═══╝ ██╔══██║██║╚════██║██╔══██║██║██║╚██╗██║██║   ██║
 ██║     ██║  ██║██║███████║██║  ██║██║██║ ╚████║╚██████╔╝
 ╚═╝     ╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝
{C.RESET}
{C.YELLOW}        AWARENESS TRAINING MODULE — CodeAlpha Internship{C.RESET}
{C.DIM}        ──────────────────────────────────────────────────{C.RESET}
""")

# ─────────────────────────────────────────────
#  MODULE 1: WHAT IS PHISHING
# ─────────────────────────────────────────────
def module_1():
    clear()
    print(f"\n{C.CYAN}{C.BOLD}  ╔══════════════════════════════════════╗")
    print(f"  ║  MODULE 1: What is Phishing?         ║")
    print(f"  ╚══════════════════════════════════════╝{C.RESET}\n")

    slow_print(f"{C.WHITE}  Phishing is a type of social engineering attack where{C.RESET}")
    slow_print(f"{C.WHITE}  cybercriminals disguise themselves as trusted entities to{C.RESET}")
    slow_print(f"{C.WHITE}  steal sensitive information like passwords, credit card{C.RESET}")
    slow_print(f"{C.WHITE}  numbers, and personal data.{C.RESET}\n")

    print(f"{C.YELLOW}  ▶  KEY STATISTICS:{C.RESET}")
    stats = [
        ("3.4 Billion",  "phishing emails sent every day"),
        ("36%",          "of data breaches involve phishing"),
        ("$17,700",      "lost per minute due to phishing attacks"),
        ("96%",          "of phishing attacks arrive via email"),
    ]
    for val, desc in stats:
        print(f"{C.GREEN}    ✦ {C.BOLD}{val}{C.RESET}{C.WHITE}  — {desc}{C.RESET}")
        time.sleep(0.2)

    print(f"\n{C.YELLOW}  ▶  TYPES OF PHISHING:{C.RESET}")
    types = [
        ("🎣  Email Phishing",    "Mass emails impersonating banks, services, etc."),
        ("🎯  Spear Phishing",    "Targeted attack using victim's personal info"),
        ("🐳  Whaling",           "Targeting high-profile executives (CEO, CFO)"),
        ("📱  Smishing",          "Phishing via SMS text messages"),
        ("📞  Vishing",           "Voice call phishing (fake tech support, IRS)"),
        ("🌐  Clone Phishing",    "Duplicating a legitimate email with malicious links"),
        ("🔗  Pharming",          "Redirecting users to fake websites via DNS poisoning"),
    ]
    for name, desc in types:
        print(f"\n{C.CYAN}    {name}{C.RESET}")
        print(f"{C.DIM}      {desc}{C.RESET}")
        time.sleep(0.15)

    pause()

# ─────────────────────────────────────────────
#  MODULE 2: RECOGNIZING PHISHING EMAILS
# ─────────────────────────────────────────────
def module_2():
    clear()
    print(f"\n{C.CYAN}{C.BOLD}  ╔══════════════════════════════════════╗")
    print(f"  ║  MODULE 2: Recognizing Phishing      ║")
    print(f"  ║           Emails & Fake Websites     ║")
    print(f"  ╚══════════════════════════════════════╝{C.RESET}\n")

    print(f"{C.YELLOW}  ─── EXAMPLE PHISHING EMAIL ───────────────────────────{C.RESET}\n")
    print(f"{C.DIM}  ┌──────────────────────────────────────────────────────┐")
    print(f"  │ {C.RESET}{C.WHITE}FROM:{C.RESET}     {C.RED}security@paypa1.com{C.RESET}  {C.RED}⚠ FAKE DOMAIN!{C.RESET}")
    print(f"{C.DIM}  │ {C.RESET}{C.WHITE}TO:{C.RESET}       victim@email.com")
    print(f"{C.DIM}  │ {C.RESET}{C.WHITE}SUBJECT:{C.RESET}  {C.RED}⚠ URGENT:{C.RESET} Your account has been compromised!")
    print(f"{C.DIM}  ├──────────────────────────────────────────────────────┤{C.RESET}")
    print(f"  │")
    print(f"  │  Dear Valued Customer,")
    print(f"  │")
    print(f"  │  We have detected {C.RED}suspicious activity{C.RESET} on your account.")
    print(f"  │  Your account will be {C.RED}SUSPENDED within 24 hours{C.RESET}")
    print(f"  │  unless you verify your identity immediately.")
    print(f"  │")
    print(f"  │  {C.RED}Click here to verify: http://paypa1-secure.xyz/login{C.RESET}")
    print(f"  │                         {C.RED}⚠ FAKE LINK!{C.RESET}")
    print(f"  │")
    print(f"  │  {C.RED}Failure to act will result in permanent suspension.{C.RESET}")
    print(f"  │  {C.RED}⚠ CREATES URGENCY — Classic phishing tactic!{C.RESET}")
    print(f"  │")
    print(f"{C.DIM}  └──────────────────────────────────────────────────────┘{C.RESET}\n")

    print(f"{C.YELLOW}  ▶  RED FLAGS IN THIS EMAIL:{C.RESET}")
    flags = [
        ("Sender domain 'paypa1.com'",      "Uses '1' instead of 'l' — typosquatting"),
        ("Creates urgency / fear",           "Pressures you to act without thinking"),
        ("Suspicious URL 'paypa1-secure.xyz'","Fake domain, not PayPal's real site"),
        ("Generic greeting",                 "'Dear Valued Customer' — not your name"),
        ("Threatens consequences",           "'Permanent suspension' — scare tactic"),
    ]
    for i, (flag, reason) in enumerate(flags, 1):
        print(f"\n{C.RED}    [{i}] ⚑ {flag}{C.RESET}")
        print(f"{C.DIM}        → {reason}{C.RESET}")
        time.sleep(0.2)

    print(f"\n{C.YELLOW}  ▶  HOW TO SPOT FAKE WEBSITES:{C.RESET}")
    website_tips = [
        "Check the URL — look for misspellings (gooogle.com, paypa1.com)",
        "Look for HTTPS but remember: HTTPS alone doesn't mean safe",
        "Examine the domain carefully (paypal.com vs paypal.secure-login.com)",
        "Watch for poor grammar and unprofessional design",
        "Hover over links before clicking — check where they lead",
        "Use a URL checker like Google Safe Browsing or VirusTotal",
    ]
    for tip in website_tips:
        print(f"{C.GREEN}    ✓ {C.RESET}{tip}")
        time.sleep(0.15)

    pause()

# ─────────────────────────────────────────────
#  MODULE 3: SOCIAL ENGINEERING TACTICS
# ─────────────────────────────────────────────
def module_3():
    clear()
    print(f"\n{C.CYAN}{C.BOLD}  ╔══════════════════════════════════════╗")
    print(f"  ║  MODULE 3: Social Engineering        ║")
    print(f"  ║           Tactics Used by Attackers  ║")
    print(f"  ╚══════════════════════════════════════╝{C.RESET}\n")

    slow_print(f"{C.WHITE}  Attackers exploit human psychology — not just technology.{C.RESET}")
    slow_print(f"{C.WHITE}  They manipulate emotions and trust to bypass security.{C.RESET}\n")

    tactics = [
        {
            "name":    "⏰  URGENCY & SCARCITY",
            "example": '"Your account will be deleted in 1 hour!"',
            "why":     "Panic stops rational thinking. You click before you think.",
        },
        {
            "name":    "😨  FEAR & THREATS",
            "example": '"Legal action will be taken unless you respond now."',
            "why":     "Fear overrides caution and causes impulsive decisions.",
        },
        {
            "name":    "🏛  AUTHORITY",
            "example": '"This is the IRS. You owe back taxes. Call immediately."',
            "why":     "People comply with perceived authority figures.",
        },
        {
            "name":    "🎁  REWARDS & GREED",
            "example": '"You won a $1000 Amazon gift card! Claim it now."',
            "why":     "The promise of reward lowers suspicion.",
        },
        {
            "name":    "🤝  FAMILIARITY & TRUST",
            "example": '"Hi, I\'m John from IT. I need your password to fix an issue."',
            "why":     "Impersonating known entities builds false trust.",
        },
        {
            "name":    "🎭  PRETEXTING",
            "example": '"I\'m calling from your bank\'s fraud department..."',
            "why":     "A fabricated scenario makes the request seem legitimate.",
        },
        {
            "name":    "🔄  RECIPROCITY",
            "example": '"We gave you a free gift, just complete this survey..."',
            "why":     "Feeling obligated to return a favor lowers your guard.",
        },
    ]

    for t in tactics:
        print(f"\n{C.MAGENTA}{C.BOLD}  {t['name']}{C.RESET}")
        print(f"{C.YELLOW}    Example: {C.ITALIC if hasattr(C,'ITALIC') else ''}\"{t['example']}\"{C.RESET}")
        print(f"{C.DIM}    Why it works: {t['why']}{C.RESET}")
        time.sleep(0.2)

    print(f"\n\n{C.CYAN}  ▶  REAL-WORLD EXAMPLES:{C.RESET}")
    examples = [
        ("Twitter Hack 2020",    "Attackers called Twitter employees pretending to be IT staff,\n"
                                  "       gained credentials, and hijacked accounts of Musk, Obama, Biden."),
        ("RSA SecurID Breach",   "A targeted spear-phishing email with Excel attachment\n"
                                  "       compromised RSA's authentication tokens worth millions."),
        ("Sony Pictures Hack",   "Employees received fake Apple ID phishing emails;\n"
                                  "       attackers used credentials to penetrate the network."),
        ("COVID-19 Phishing",    "WHO impersonation emails sent to millions offering\n"
                                  "       'safety information' while installing malware."),
    ]
    for name, detail in examples:
        print(f"\n{C.RED}  ◉ {C.BOLD}{name}{C.RESET}")
        print(f"{C.DIM}    {detail}{C.RESET}")
        time.sleep(0.2)

    pause()

# ─────────────────────────────────────────────
#  MODULE 4: BEST PRACTICES
# ─────────────────────────────────────────────
def module_4():
    clear()
    print(f"\n{C.CYAN}{C.BOLD}  ╔══════════════════════════════════════╗")
    print(f"  ║  MODULE 4: Best Practices &          ║")
    print(f"  ║           Protection Tips            ║")
    print(f"  ╚══════════════════════════════════════╝{C.RESET}\n")

    categories = {
        f"{C.GREEN}  EMAIL SAFETY{C.RESET}": [
            "Never click links in unexpected emails — go directly to the website",
            "Verify sender's email address character by character",
            "Don't open attachments from unknown senders",
            "Use email filters and spam detection tools",
            "Confirm requests via a separate communication channel",
        ],
        f"{C.GREEN}  PASSWORD & ACCOUNT SECURITY{C.RESET}": [
            "Enable Multi-Factor Authentication (MFA) on all accounts",
            "Use a password manager (Bitwarden, 1Password)",
            "Never reuse passwords across multiple sites",
            "Use long passphrases (e.g., 'PurpleTiger$Runs@Night')",
            "Regularly audit and change passwords",
        ],
        f"{C.GREEN}  BROWSING & LINKS{C.RESET}": [
            "Hover over links before clicking to see the actual URL",
            "Type important URLs directly into the browser",
            "Use browser extensions like uBlock Origin, HTTPS Everywhere",
            "Verify SSL certificates on sensitive websites",
            "Use Google Safe Browsing or VirusTotal to check URLs",
        ],
        f"{C.GREEN}  ORGANIZATIONAL PRACTICES{C.RESET}": [
            "Conduct regular phishing simulation training",
            "Report suspicious emails to your IT/security team",
            "Follow the 'Trust but Verify' policy for all requests",
            "Never share credentials — legitimate IT never asks for passwords",
            "Use endpoint protection software and keep it updated",
        ],
    }

    for cat, tips in categories.items():
        print(f"\n{cat}")
        for tip in tips:
            print(f"{C.DIM}    ▸ {C.RESET}{tip}")
            time.sleep(0.1)

    print(f"\n\n{C.YELLOW}  ▶  WHAT TO DO IF YOU'RE PHISHED:{C.RESET}")
    steps = [
        "Disconnect from the internet immediately",
        "Change all passwords from a secure, unaffected device",
        "Enable MFA on all accounts",
        "Notify your bank and relevant institutions",
        "Report to your IT security team",
        "File a report at reportphishing@apwg.org or IC3.gov",
        "Monitor accounts for suspicious activity",
    ]
    for i, step in enumerate(steps, 1):
        print(f"{C.RED}    Step {i}: {C.RESET}{step}")
        time.sleep(0.15)

    pause()

# ─────────────────────────────────────────────
#  MODULE 5: INTERACTIVE QUIZ
# ─────────────────────────────────────────────
QUIZ_QUESTIONS = [
    {
        "q": "Which of the following is a sign of a phishing email?",
        "options": [
            "A) Email from your boss using the company domain",
            "B) An urgent request to click a link and verify your password",
            "C) A newsletter you subscribed to last week",
            "D) A calendar invite from a known colleague",
        ],
        "answer": "B",
        "explanation": "Urgent requests to click links and verify credentials are classic phishing tactics designed to create panic.",
    },
    {
        "q": "You receive an email from 'support@paypa1.com' asking you to reset your password. What should you do?",
        "options": [
            "A) Click the link since PayPal is a trusted company",
            "B) Forward the email to friends to warn them",
            "C) Ignore it — the domain 'paypa1.com' uses '1' instead of 'l' (typosquatting)",
            "D) Reply asking if the email is legitimate",
        ],
        "answer": "C",
        "explanation": "Typosquatting replaces letters with similar-looking characters. 'paypa1.com' is NOT 'paypal.com'. Never trust such domains.",
    },
    {
        "q": "What is 'Spear Phishing'?",
        "options": [
            "A) Phishing attacks that use fishing-themed lures",
            "B) Mass phishing emails sent to thousands of people",
            "C) Targeted phishing attacks using personal info about a specific victim",
            "D) Phishing via social media platforms only",
        ],
        "answer": "C",
        "explanation": "Spear phishing targets specific individuals using personalized information gathered from social media or previous data breaches.",
    },
    {
        "q": "A website URL shows 'https://'. Does this mean it is safe?",
        "options": [
            "A) Yes — HTTPS always means the website is legitimate",
            "B) No — HTTPS only encrypts the connection, not the legitimacy of the site",
            "C) Only if the website has a green padlock",
            "D) Yes — only banks and government sites use HTTPS",
        ],
        "answer": "B",
        "explanation": "HTTPS ensures your connection is encrypted but attackers can also use HTTPS on fake sites. Always verify the full domain name.",
    },
    {
        "q": "Someone calls you claiming to be from Microsoft saying your computer is infected. They ask for remote access. What do you do?",
        "options": [
            "A) Give them access — Microsoft knows best",
            "B) Ask for their employee ID then comply",
            "C) Hang up — Microsoft does NOT make unsolicited support calls",
            "D) Ask them to call back later",
        ],
        "answer": "C",
        "explanation": "This is a classic 'Vishing' (Voice Phishing) attack. Microsoft, Apple, and the IRS do NOT make unsolicited calls. Hang up immediately.",
    },
    {
        "q": "What is the BEST way to verify a suspicious link without clicking it?",
        "options": [
            "A) Click it quickly and close the tab if it looks wrong",
            "B) Hover over the link to see the actual URL, or use VirusTotal",
            "C) Copy and paste it into an email to a friend",
            "D) Search for the link text on Google",
        ],
        "answer": "B",
        "explanation": "Hovering over links reveals the real destination URL. VirusTotal (virustotal.com) also lets you safely check URLs before visiting.",
    },
    {
        "q": "Which of these is the STRONGEST password?",
        "options": [
            "A) password123",
            "B) P@ssw0rd",
            "C) BlueSky$Elephant#Rain9",
            "D) qwerty!2024",
        ],
        "answer": "C",
        "explanation": "Long passphrases with mixed characters are strongest. 'BlueSky$Elephant#Rain9' is long, random, and hard to brute-force.",
    },
    {
        "q": "What should you do FIRST if you accidentally clicked a phishing link?",
        "options": [
            "A) Restart your computer",
            "B) Disconnect from the internet immediately",
            "C) Delete the email",
            "D) Change only your email password",
        ],
        "answer": "B",
        "explanation": "Disconnecting from the internet prevents malware from communicating with the attacker's server and stops further data exfiltration.",
    },
]

def module_5_quiz():
    clear()
    print(f"\n{C.CYAN}{C.BOLD}  ╔══════════════════════════════════════╗")
    print(f"  ║  MODULE 5: Interactive Quiz           ║")
    print(f"  ║           Test Your Knowledge         ║")
    print(f"  ╚══════════════════════════════════════╝{C.RESET}\n")

    slow_print(f"{C.WHITE}  Let's test what you've learned! Answer each question carefully.{C.RESET}")
    slow_print(f"{C.DIM}  Type the letter of your answer (A, B, C, or D) and press ENTER.{C.RESET}\n")
    time.sleep(1)

    questions = random.sample(QUIZ_QUESTIONS, min(6, len(QUIZ_QUESTIONS)))
    score = 0
    total = len(questions)

    for i, q in enumerate(questions, 1):
        clear()
        print(f"\n{C.CYAN}  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print(f"  QUESTION {i} of {total}{C.RESET}")
        print(f"\n{C.WHITE}{C.BOLD}  {q['q']}{C.RESET}\n")
        for opt in q['options']:
            print(f"    {opt}")

        print()
        while True:
            ans = input(f"{C.YELLOW}  Your answer: {C.RESET}").strip().upper()
            if ans in ['A', 'B', 'C', 'D']:
                break
            print(f"{C.RED}  Please enter A, B, C, or D.{C.RESET}")

        if ans == q['answer']:
            print(f"\n{C.GREEN}  ✅  CORRECT! Well done!{C.RESET}")
            score += 1
        else:
            print(f"\n{C.RED}  ❌  INCORRECT. The correct answer was: {C.BOLD}{q['answer']}{C.RESET}")

        print(f"\n{C.CYAN}  💡 Explanation:{C.RESET}")
        print(f"{C.DIM}  {q['explanation']}{C.RESET}")
        time.sleep(0.5)
        pause()

    # RESULTS
    clear()
    percent = int((score / total) * 100)
    print(f"\n{C.CYAN}{C.BOLD}  ╔══════════════════════════════════════╗")
    print(f"  ║           QUIZ RESULTS               ║")
    print(f"  ╚══════════════════════════════════════╝{C.RESET}\n")

    print(f"  You scored: {C.BOLD}{C.YELLOW}{score}/{total}{C.RESET}  ({percent}%)\n")

    # Visual bar
    filled = int(percent / 5)
    bar = f"{'█' * filled}{'░' * (20 - filled)}"
    if percent >= 80:
        color = C.GREEN
    elif percent >= 50:
        color = C.YELLOW
    else:
        color = C.RED
    print(f"  [{color}{bar}{C.RESET}] {percent}%\n")

    if percent == 100:
        slow_print(f"{C.GREEN}{C.BOLD}  🏆 PERFECT SCORE! You're a Phishing Expert!{C.RESET}")
    elif percent >= 80:
        slow_print(f"{C.GREEN}  🎉 Excellent! You're well-prepared against phishing attacks!{C.RESET}")
    elif percent >= 60:
        slow_print(f"{C.YELLOW}  👍 Good job! Review the modules you missed to strengthen your knowledge.{C.RESET}")
    elif percent >= 40:
        slow_print(f"{C.YELLOW}  ⚠  Fair effort. We recommend revisiting the training modules.{C.RESET}")
    else:
        slow_print(f"{C.RED}  ❌ You need more practice. Phishing attacks are dangerous — please review all modules!{C.RESET}")

    pause()

# ─────────────────────────────────────────────
#  SIMULATE A PHISHING ATTACK (Demo)
# ─────────────────────────────────────────────
def module_6_demo():
    clear()
    print(f"\n{C.CYAN}{C.BOLD}  ╔══════════════════════════════════════╗")
    print(f"  ║  MODULE 6: Live Phishing Demo        ║")
    print(f"  ║           (Educational Simulation)   ║")
    print(f"  ╚══════════════════════════════════════╝{C.RESET}\n")

    slow_print(f"{C.YELLOW}  ⚠  This is a SIMULATED phishing scenario for education only.{C.RESET}\n")

    print(f"{C.WHITE}  You receive the following email:{C.RESET}\n")
    print(f"{C.DIM}  ┌─────────────────────────────────────────────────────────┐")
    print(f"  │{C.RESET} FROM:    {C.RED}it-support@company-helpdesk.net{C.RESET}{C.DIM}               │")
    print(f"  │{C.RESET} SUBJECT: {C.RED}Action Required: Verify Your Company Account{C.RESET}{C.DIM}  │")
    print(f"  ├─────────────────────────────────────────────────────────┤{C.RESET}")
    print(f"  │                                                          │")
    print(f"  │  Dear Employee,                                          │")
    print(f"  │                                                          │")
    print(f"  │  Our IT systems have detected unauthorized access on     │")
    print(f"  │  your account. You MUST verify your credentials within   │")
    print(f"  │  2 hours or your access will be permanently revoked.     │")
    print(f"  │                                                          │")
    print(f"  │  {C.BLUE}[VERIFY NOW] → http://company-helpdesk.net/login{C.RESET}      │")
    print(f"  │                                                          │")
    print(f"  │  IT Security Team                                        │")
    print(f"{C.DIM}  └─────────────────────────────────────────────────────────┘{C.RESET}\n")

    print(f"\n{C.WHITE}  What do you do?{C.RESET}")
    print(f"    A) Click the verification link immediately")
    print(f"    B) Reply to the email asking for more details")
    print(f"    C) Call the IT department directly using the official number")
    print(f"    D) Forward to all colleagues to warn them")

    while True:
        choice = input(f"\n{C.YELLOW}  Your choice: {C.RESET}").strip().upper()
        if choice in ['A','B','C','D']:
            break
        print(f"{C.RED}  Please enter A, B, C, or D.{C.RESET}")

    print()
    if choice == 'C':
        print(f"{C.GREEN}  ✅ CORRECT RESPONSE!{C.RESET}")
        print(f"\n{C.WHITE}  You chose to verify through an official channel.{C.RESET}")
        print(f"{C.DIM}  Always use known, trusted contact methods — never those provided in the suspicious email.{C.RESET}")
    elif choice == 'A':
        print(f"{C.RED}  ❌ YOU'VE BEEN PHISHED!{C.RESET}")
        print(f"\n{C.RED}  [SIMULATED] Malicious site loaded. Credentials captured.{C.RESET}")
        print(f"{C.DIM}  The link led to a fake login page that stole your username and password.{C.RESET}")
    elif choice == 'B':
        print(f"{C.YELLOW}  ⚠  RISKY CHOICE!{C.RESET}")
        print(f"{C.DIM}  Replying confirms your email is active. Attackers can use this for further attacks.{C.RESET}")
    elif choice == 'D':
        print(f"{C.YELLOW}  ⚠  NOT IDEAL!{C.RESET}")
        print(f"{C.DIM}  Forwarding spreads the phishing email. Report to IT Security instead — don't forward.{C.RESET}")

    print(f"\n{C.CYAN}  ▶  RED FLAGS IN THAT EMAIL:{C.RESET}")
    red_flags = [
        "Domain 'company-helpdesk.net' — NOT your company's official domain",
        "Creates urgency: '2 hours or access revoked'",
        "Generic greeting: 'Dear Employee' — not your actual name",
        "Pressures immediate action without verification",
        "Link domain doesn't match company's official website",
    ]
    for flag in red_flags:
        print(f"{C.RED}    ⚑ {C.RESET}{flag}")
        time.sleep(0.15)

    pause()

# ─────────────────────────────────────────────
#  MAIN MENU
# ─────────────────────────────────────────────
def main_menu():
    banner()
    print(f"{C.WHITE}  Welcome to the Phishing Awareness Training Program.{C.RESET}")
    print(f"{C.DIM}  This module is designed to educate users about phishing attacks,{C.RESET}")
    print(f"{C.DIM}  social engineering, and best practices to stay secure online.{C.RESET}\n")

    modules = [
        ("1", "What is Phishing?                  (Theory + Types)"),
        ("2", "Recognizing Phishing Emails         (Red Flags + Fake Sites)"),
        ("3", "Social Engineering Tactics          (Psychology + Real Examples)"),
        ("4", "Best Practices & Protection         (Tips + Incident Response)"),
        ("5", "Interactive Quiz                    (Test Your Knowledge)"),
        ("6", "Live Phishing Demo                  (Simulation Scenario)"),
        ("7", "Run Full Training (All Modules)"),
        ("0", "Exit"),
    ]

    print(f"{C.CYAN}  ─── TRAINING MODULES ───────────────────────────────────{C.RESET}")
    for num, name in modules:
        if num == "7":
            print(f"\n{C.GREEN}  [{num}] {name}{C.RESET}")
        elif num == "0":
            print(f"{C.RED}  [{num}] {name}{C.RESET}")
        else:
            print(f"{C.WHITE}  [{num}] {name}{C.RESET}")

    print()
    return input(f"{C.YELLOW}  Select an option: {C.RESET}").strip()

# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
def main():
    module_map = {
        "1": module_1,
        "2": module_2,
        "3": module_3,
        "4": module_4,
        "5": module_5_quiz,
        "6": module_6_demo,
    }

    while True:
        choice = main_menu()

        if choice == "0":
            clear()
            print(f"\n{C.CYAN}{C.BOLD}  Thank you for completing the Phishing Awareness Training!{C.RESET}")
            print(f"{C.DIM}  Stay vigilant. Stay secure. — CodeAlpha Cybersecurity Internship{C.RESET}\n")
            sys.exit(0)

        elif choice == "7":
            for fn in module_map.values():
                fn()
            clear()
            print(f"\n{C.GREEN}{C.BOLD}  ✅ Full Training Complete! You've finished all modules.{C.RESET}\n")
            pause()

        elif choice in module_map:
            module_map[choice]()

        else:
            print(f"{C.RED}  Invalid choice. Please select a valid option.{C.RESET}")
            time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{C.DIM}  Training interrupted. Stay safe!{C.RESET}\n")
        sys.exit(0)
