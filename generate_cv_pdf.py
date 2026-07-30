"""
Generate PDF resume for Yuhananda Aditama using fpdf2.
Output: resume/yuhananda-aditama-cv.pdf
"""

from fpdf import FPDF
from fpdf.enums import XPos, YPos

# ── Colours ──────────────────────────────────────────────────────────────────
BLACK  = (31,  35,  40)
MUTED  = (87,  96, 106)
ORANGE = (199, 82,   0)
BLUE   = (42,  93, 176)

# ── Page layout ───────────────────────────────────────────────────────────────
MARGIN   = 18
PAGE_W   = 210
BODY_W   = PAGE_W - MARGIN * 2
DATE_COL = 45
BULLET_W = BODY_W - DATE_COL - 6


class CV(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('DejaVu', 'B', 8)
            self.set_text_color(*MUTED)
            self.set_y(10)
            self.cell(0, 5,
                      f'Yuhananda Aditama - Curriculum Vitae   page {self.page_no()}',
                      align='R',
                      new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            self.set_y(MARGIN)
            self.set_text_color(*BLACK)

    def footer(self):
        pass


def build():
    pdf = CV(orientation='P', unit='mm', format='A4')

    # Arial from Windows Fonts — full Unicode (en-dash, em-dash, arrows)
    F = r'C:\Windows\Fonts'
    pdf.add_font('DejaVu',   '',  rf'{F}\arial.ttf')
    pdf.add_font('DejaVu',  'B',  rf'{F}\arialbd.ttf')
    pdf.add_font('DejaVu',  'I',  rf'{F}\ariali.ttf')
    pdf.add_font('DejaVu', 'BI',  rf'{F}\arialbi.ttf')

    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.add_page()
    pdf.set_margins(MARGIN, MARGIN, MARGIN)
    pdf.set_y(MARGIN)

    # ── section_header ───────────────────────────────────────────────────────
    def section_header(title):
        pdf.ln(4)
        pdf.set_font('DejaVu', 'B', 8.5)
        pdf.set_text_color(*ORANGE)
        pdf.cell(0, 5, title.upper(),
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_draw_color(229, 231, 235)
        pdf.set_line_width(0.4)
        pdf.line(MARGIN, pdf.get_y(), MARGIN + BODY_W, pdf.get_y())
        pdf.ln(3)
        pdf.set_text_color(*BLACK)

    # ── body text ────────────────────────────────────────────────────────────
    def body(text, size=10, style='', color=BLACK, indent=0, after=1.5):
        pdf.set_font('DejaVu', style, size)
        pdf.set_text_color(*color)
        pdf.set_x(MARGIN + indent)
        pdf.multi_cell(BODY_W - indent, 4.5, text,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        if after:
            pdf.ln(after)
        pdf.set_text_color(*BLACK)

    # ── role header ──────────────────────────────────────────────────────────
    def role_header(date, org):
        pdf.ln(3)
        pdf.set_font('DejaVu', '', 9)
        pdf.set_text_color(*MUTED)
        pdf.set_x(MARGIN)
        pdf.cell(DATE_COL, 4.5, date)
        pdf.set_font('DejaVu', 'B', 10)
        pdf.set_text_color(*BLACK)
        pdf.multi_cell(BODY_W - DATE_COL, 4.5, org,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # ── role title ───────────────────────────────────────────────────────────
    def role_title(title):
        pdf.set_font('DejaVu', 'BI', 9.5)
        pdf.set_text_color(*BLUE)
        pdf.set_x(MARGIN + DATE_COL)
        pdf.multi_cell(BODY_W - DATE_COL, 4.5, title,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(1.5)
        pdf.set_text_color(*BLACK)

    # ── bullet ───────────────────────────────────────────────────────────────
    def bullet(text, gray=False, bold=False):
        color = MUTED if gray else BLACK
        style = 'B' if bold else ''
        pdf.set_font('DejaVu', style, 9.5)
        pdf.set_text_color(*color)
        pdf.set_x(MARGIN + DATE_COL + 1)
        pdf.cell(5, 4.5, '\u2022')   # •
        pdf.set_x(MARGIN + DATE_COL + 6)
        pdf.multi_cell(BULLET_W, 4.5, text,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(0.5)
        pdf.set_text_color(*BLACK)

    # ── skill row ────────────────────────────────────────────────────────────
    def skill_row(label, value):
        pdf.set_x(MARGIN)
        pdf.set_font('DejaVu', 'B', 9.5)
        pdf.set_text_color(*BLACK)
        pdf.cell(38, 4.5, label)
        pdf.set_font('DejaVu', '', 9.5)
        pdf.multi_cell(BODY_W - 38, 4.5, value,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(1.5)

    # ══════════════════════════════════════════════════════════════════════════
    # NAME + CONTACT
    # ══════════════════════════════════════════════════════════════════════════
    pdf.set_font('DejaVu', 'B', 20)
    pdf.set_text_color(*BLACK)
    pdf.cell(0, 10, 'Yuhananda Aditama',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1)

    pdf.set_font('DejaVu', '', 9)
    pdf.set_text_color(*MUTED)
    # Split into two rows so the line never overflows the page width
    row1 = 'yuhananda.aditama.tech@gmail.com   |   +62 857 9926 1521   |   Yogyakarta, Indonesia'
    row2 = 'linkedin.com/in/yuhanadit   |   github.com/yuhanadit-tech'
    pdf.cell(0, 4.5, row1, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.cell(0, 4.5, row2, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)
    pdf.set_draw_color(229, 231, 235)
    pdf.set_line_width(0.4)
    pdf.line(MARGIN, pdf.get_y(), MARGIN + BODY_W, pdf.get_y())
    pdf.ln(3)
    pdf.set_text_color(*BLACK)

    # ══════════════════════════════════════════════════════════════════════════
    # SUMMARY
    # ══════════════════════════════════════════════════════════════════════════
    section_header('Summary')
    body(
        'Results-driven Application Developer and Technical Consultant with 7+ years of '
        'experience spanning Android mobile development, backend engineering, enterprise '
        'systems, and AI tooling. Proficient in Kotlin, Java, Spring Boot, and cloud-native '
        'technologies, with a track record of delivering production-grade mobile applications, '
        'architecting clean and maintainable codebases, and coaching engineering talent through '
        'hands-on bootcamp instruction. Currently at IBM Delivery Indonesia, applying AI '
        'Engineering practices and implementing enterprise-scale quality platforms.',
        size=10, after=2
    )

    # ══════════════════════════════════════════════════════════════════════════
    # WORK EXPERIENCE
    # ══════════════════════════════════════════════════════════════════════════
    section_header('Work Experience')

    role_header('Sep 2018 \u2013 Nov 2018', 'XSIS Mitra Utama')
    role_title('Bootcamp Participant \u2014 Java Android Developer Track')
    bullet('Completed an intensive Android development bootcamp covering the full mobile engineering stack')
    bullet('Mastered core languages (Kotlin, Java), architecture patterns (MVVM, MVI, MVP, MVC), and reactive programming (Coroutines, RxJava, Flow)')
    bullet('Built foundational skills in UI development (Jetpack Compose, RecyclerView, Navigation Components) and dependency injection (Dagger, Hilt, Koin)')
    bullet('Worked with Firebase suite (Firestore, Auth, Crashlytics, FCM), Retrofit/OkHttp networking, and Room/DataStore persistence')
    bullet('Applied testing and quality tools: Espresso, JUnit, Ktlint, LeakCanary, SonarQube')
    bullet('Distributed apps via Firebase Distribution, Google Play Store (signed APK)')

    role_header('Nov 2018 \u2013 Jun 2020', 'XSIS Mitra Utama \u2192 PT Sandika Cahaya Mandiri (liteBIG)')
    role_title('Technical Consultant \u2014 Java Android Developer')
    bullet('Maintained and evolved liteBIG SuperApps \u2014 a multi-feature platform combining chat, social media timeline, marketplace, donation, and PPOB')
    bullet('Designed and built the social media and marketplace modules from scratch as new product verticals')
    bullet('Led the architectural migration from liteBIG Messenger to the full liteBIG SuperApps platform')
    bullet('Developed multiple white-label applications derived from the SuperApps base for external clients with custom requirements')
    bullet('Implemented XMPP-based secure messaging with end-to-end encryption (OMEMO, OTR, OpenPGP), file sharing, and read receipts')
    bullet('Applied XMPP protocol extensions (XEP-0065, XEP-0198, XEP-0280, XEP-0313, XEP-0363) to optimise sync, file transfer, and battery performance', gray=True)

    role_header('Nov 2018 \u2013 Jun 2020', 'XSIS Mitra Utama \u2192 PT Tri Adi Bersama (AnterAja)')
    role_title('Technical Consultant \u2014 Kotlin Android Developer')
    bullet('Maintained AnterAja B2B internal logistics app and AnterAja B2C consumer app on Google Play Store')
    bullet('Architected and built a cargo monitoring application and a separate COD (Cash on Delivery) application from the ground up')
    bullet('Integrated MoEngage analytics and Firebase Analytics for user behaviour tracking and campaign measurement')
    bullet('Created reusable Android artifact libraries shared across multiple AnterAja internal applications')
    bullet('Implemented package label printing for logistics operations and Google Maps API integration for real-time shipment tracking')
    bullet('Enforced Clean Code principles and MVVM architecture across the codebase, and implemented Unit Tests, Incremental Tests, and SonarQube for code quality analysis')

    role_header('Jun 2022 \u2013 May 2025', 'XSIS Mitra Utama')
    role_title('Bootcamp Instructor & Curriculum Developer')
    bullet('Designed and delivered bootcamp curricula for Spring Boot (backend, Thymeleaf, PostgreSQL, message brokers, containers, microservices), Kotlin Android, and QA Automation tracks')
    bullet('Taught QA Automation covering manual testing, JMeter, Postman, Katalon Studio, SDLC/STLC, and testing methodologies')
    bullet('Authored end-to-end syllabi for two new tracks: Next.js Fullstack + TypeScript and .NET Core Backend + Vue.js Frontend')
    bullet('Mentored cohorts of engineers from fundamentals to production-ready mobile and backend development')
    bullet('Bridged theoretical concepts with hands-on project delivery, achieving high graduate employment rates')
    bullet('Maintained and updated curriculum content to reflect industry trends and tooling evolution')

    role_header('May 2025 \u2013 Present', 'IBM Delivery Indonesia')
    role_title('Application Developer')
    bullet('Participated in enterprise training on large-scale business systems including ERP (Oracle) and CRM (Salesforce)')
    bullet('Implemented IBM Ignite Quality Platform Plus (IQP+) \u2014 a full lifecycle testing platform supporting end-to-end quality assurance workflows', bold=True)
    bullet('Applied AI Engineering and Vibe Coding practices using IBM Consulting Advantage and IBM Bob to accelerate delivery')
    bullet('Collaborated with cross-functional teams to integrate quality platform tooling into client delivery pipelines')
    bullet('Contributed to AI-assisted development workflows, leveraging large language models for code generation and review')
    bullet("Supported IBM's consulting practice in enterprise digital transformation engagements")

    # ══════════════════════════════════════════════════════════════════════════
    # EDUCATION
    # ══════════════════════════════════════════════════════════════════════════
    section_header('Education')
    pdf.ln(1)
    pdf.set_font('DejaVu', '', 9)
    pdf.set_text_color(*MUTED)
    pdf.set_x(MARGIN)
    pdf.cell(DATE_COL, 4.5, 'Graduated 2018')
    pdf.set_font('DejaVu', 'B', 10)
    pdf.set_text_color(*BLACK)
    pdf.cell(0, 4.5, "Bachelor's Degree in Mathematics Education",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('DejaVu', '', 9.5)
    pdf.set_text_color(*MUTED)
    pdf.set_x(MARGIN + DATE_COL)
    pdf.cell(0, 4.5, 'Yogyakarta State University',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('DejaVu', 'I', 8.5)
    pdf.set_x(MARGIN + DATE_COL)
    pdf.multi_cell(BODY_W - DATE_COL, 4,
        '38 courses including: Calculus, Linear Algebra, Discrete Mathematics, Numerical Methods, '
        'Statistics, Abstract Algebra, Complex Variables, Differential Equations, Operations Research, '
        'Linear Programming, Computer Programming, Applied Computing',
        new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*BLACK)

    # ══════════════════════════════════════════════════════════════════════════
    # CERTIFICATIONS
    # ══════════════════════════════════════════════════════════════════════════
    section_header('Certifications')
    pdf.ln(1)
    # Oracle badge
    pdf.set_font('DejaVu', 'B', 7)
    pdf.set_text_color(*ORANGE)
    pdf.set_fill_color(255, 244, 237)
    pdf.set_draw_color(244, 162, 97)
    pdf.set_line_width(0.3)
    pdf.set_x(MARGIN)
    badge_y = pdf.get_y()
    pdf.cell(16, 4, 'ORACLE', border=1, fill=True, align='C',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('DejaVu', '', 8.5)
    pdf.set_text_color(*MUTED)
    pdf.set_x(MARGIN)
    pdf.cell(0, 4, 'Active', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    # title to the right of badge
    pdf.set_xy(MARGIN + DATE_COL, badge_y)
    pdf.set_font('DejaVu', 'B', 10)
    pdf.set_text_color(*BLACK)
    pdf.cell(0, 4.5, 'Oracle APEX Cloud Developer Professional',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('DejaVu', '', 9)
    pdf.set_text_color(*MUTED)
    pdf.set_x(MARGIN + DATE_COL)
    pdf.cell(0, 4, 'Issued by Oracle', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('DejaVu', '', 9)
    pdf.set_text_color(*BLACK)
    pdf.set_x(MARGIN + DATE_COL)
    pdf.multi_cell(BODY_W - DATE_COL, 4,
        'Validates expertise in building secure, scalable, AI-powered low-code enterprise '
        'applications for cloud and on-premises deployment using Oracle APEX.',
        new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('DejaVu', '', 8)
    pdf.set_text_color(*MUTED)
    pdf.set_x(MARGIN + DATE_COL)
    pdf.multi_cell(BODY_W - DATE_COL, 4,
        'https://catalog-education.oracle.com/ords/certview/sharebadge'
        '?id=E7864A821E23BCEA13AFD2F2B29D56E71BB66ADCB8F6CFDA6262E4D623D96541',
        new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*BLACK)

    # ══════════════════════════════════════════════════════════════════════════
    # TECHNICAL SKILLS
    # ══════════════════════════════════════════════════════════════════════════
    section_header('Technical Skills')
    pdf.ln(1)
    skill_row('Mobile',          'Kotlin, Java, Android SDK, Jetpack Compose, MVVM / MVI / MVP / MVC, Retrofit, OkHttp, Room, Coroutines, Flow, RxJava')
    skill_row('Backend & Web',   'Spring Boot, Microservices, PostgreSQL, .NET Core (C#), Next.js, TypeScript, Vue.js, Thymeleaf')
    skill_row('Cloud & DevOps',  'Firebase (Firestore, Auth, Analytics, Crashlytics, FCM), Google Maps API, Docker, Google Play Services')
    skill_row('Enterprise & AI', 'Salesforce CRM, Oracle ERP, Oracle APEX, IBM Ignite Quality Platform Plus (IQP+), IBM Consulting Advantage, IBM Bob')
    skill_row('Testing & QA',    'JUnit, Espresso, JMeter, Postman, Katalon, SonarQube, Manual Testing, SDLC / STLC, Ktlint, LeakCanary')
    skill_row('Tools & VCS',     'Git, GitHub, Bitbucket, GitLab, Android Studio, IntelliJ IDEA, Visual Studio Code')

    out = 'resume/yuhananda-aditama-cv.pdf'
    pdf.output(out)
    print(f'Saved: {out}  ({pdf.page} pages)')


if __name__ == '__main__':
    build()
