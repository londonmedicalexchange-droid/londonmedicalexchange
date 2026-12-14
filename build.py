#!/usr/bin/env python3
"""Build the London Medical Exchange website into ./site.

Run:  python3 build.py

All pages share one header, footer and enquiry form, so a change made here
appears everywhere. Text written as [[like this]] is a placeholder still to be
confirmed: it is shown highlighted in yellow on the page so nothing is missed.
Search this file for "[[" to find every one.
"""
import html
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "site"

# ---------------------------------------------------------------------------
# Company details: fill these in once and they update every page.
# ---------------------------------------------------------------------------
CONFIG = {
    "site_url": "https://www.londonmedicalexchange.co.uk",
    "legal_name": "[[Registered company name, e.g. London Medical Exchange Ltd]]",
    "company_number": "[[Company number]]",
    "registered_office": "[[Registered office address]]",
    "ico_number": "[[ICO registration number]]",
    "phone": "020 3488 1890",
    "phone_link": "+442034881890",
    "email": "hello@londonmedicalexchange.co.uk",
    "china_email": "hello@chinamedicalexchange.com",
    # International format, digits only, e.g. "447700900123". Leave blank until known.
    "whatsapp": "",
    "wechat_id": "[[WeChat ID]]",
    # Where enquiry forms are sent (a form service or your own server).
    # Leave blank and forms open the visitor's email app instead.
    "form_endpoint": "",
    "linkedin": "https://www.linkedin.com/company/london-medical-exchange",
    "youtube": "https://www.youtube.com/@londonmedicalexchange",
    "year": "2026",
}

NAV = [
    ("Courses", "courses.html"),
    ("Observerships", "observerships.html"),
    ("For organisations", "organisations.html"),
    ("About", "about.html"),
    ("Contact", "contact.html"),
]

# ---------------------------------------------------------------------------
# Courses. Every course page uses the same layout:
# who it's for, length, format, price, start dates, outcomes, FAQs, apply.
# ---------------------------------------------------------------------------
CATEGORIES = [
    ("postgraduate", "Postgraduate study",
     "University-awarded qualifications you can study online while you keep working."),
    ("clinical", "Clinical experience",
     "See how UK healthcare works from the inside, in person in London or online."),
    ("english", "Medical English and exams",
     "Clear, accurate English is essential to safe patient care. Our courses teach the language used in real clinical settings and prepare you for the exams you need to work abroad."),
    ("professional", "Professional development",
     "Short courses that build the leadership, clinical and digital skills modern healthcare needs."),
]

TBC_PRICE = "[[Price]]"
TBC_DATES = "[[Start dates]]"

COURSES = [
    # --- Postgraduate -----------------------------------------------------
    dict(
        slug="postgraduate-courses", cat="postgraduate",
        title="Online postgraduate courses (MSc, PGDip, PGCert)",
        short="Online MSc, PGDip and PGCert programmes delivered with Queen Mary University of London.",
        who="Doctors, nurses and allied health professionals with a first degree who want a UK postgraduate qualification without relocating.",
        fmt="Online, part-time", length="[[PGCert: x months · PGDip: x months · MSc: x months]]",
        price="[[Fees by programme]]", start=TBC_DATES,
        overview=[
            "We work with Queen Mary University of London (QMUL) to widen access to its online postgraduate programmes. You study online and part-time, so you can keep working while you gain a UK qualification.",
            "Our team helps you choose the right programme, prepare your application and enrol, and supports you while you study.",
        ],
        outcomes=[
            "A UK university award: MSc, PGDip or PGCert",
            "Specialist knowledge in your chosen subject",
            "Research and critical-appraisal skills",
            "Flexible study that fits around clinical work",
        ],
        faqs=[
            ("Which programmes can I apply for?", "[[List the QMUL programmes you currently offer.]]"),
            ("What are the entry requirements?", "[[Degree level, English language level (e.g. IELTS score), and any work experience required.]]"),
            ("Who awards the qualification?", "Queen Mary University of London awards the qualification."),
        ],
    ),
    # --- Clinical experience ---------------------------------------------
    dict(
        slug="medical-observership", cat="clinical",
        title="Medical Observership Programme",
        short="A clinical placement in London where you observe and learn alongside UK doctors and nurses in your specialty.",
        who="Qualified doctors and nurses from outside the UK who want first-hand experience of UK clinical practice.",
        fmt="In person, London", length="[[4 to 12 weeks — please confirm]]",
        price=TBC_PRICE, start=TBC_DATES,
        overview=[
            "The NHS is known worldwide for providing care free at the point of need, for its medical research and for its leading medical schools. Our observership programme gives qualified doctors and nurses from other countries the chance to see that work up close.",
            "You are placed with UK clinicians at the same professional level, within your own specialty. You observe medical practice, hospital governance, patient management and leadership, and take part in multidisciplinary team (MDT) meetings.",
            "At the end of your placement you give a 15-minute presentation to your supervisors and colleagues and receive a certificate of completion from the host hospital. Many participants go on to arrange research collaborations and further exchanges with their UK colleagues.",
        ],
        outcomes=[
            "Understanding of UK clinical governance",
            "Exposure to UK patient management and patient pathways",
            "Experience of clinical practice and procedures in your specialty",
            "Participation in MDT meetings",
            "Access to simulation training and the hospital library",
            "A certificate of completion from the host hospital",
        ],
        included=[
            "Placement arranged with our UK clinical partners",
            "Accommodation arranged in London",
            "Help with HR documents",
            "Visa support letter",
            "Private airport transfer to your accommodation",
            "UK mobile SIM card",
            "London travel card",
            "24/7 emergency contact",
        ],
        faqs=[
            ("Is this a hands-on placement?", "No. Observers watch and learn; they do not treat patients. This is because a licence from the relevant UK regulator is required for clinical practice."),
            ("Which specialties are available?", "[[List specialties, or explain how placements are matched.]]"),
            ("What documents will I need?", "[[e.g. proof of qualification, CV, references, vaccination record, English level.]]"),
            ("Do you help with visas?", "Yes. We provide a visa support letter. The visa decision itself is made by UK Visas and Immigration."),
        ],
    ),
    dict(
        slug="online-medical-observership", cat="clinical",
        title="Online Medical Observership",
        short="Learn from UK clinicians remotely, with live sessions on UK clinical practice and patient management.",
        who="Doctors and nurses who want insight into UK clinical practice without travelling to London.",
        fmt="Online, live sessions", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["[[Describe the online observership: how sessions run, who teaches, and what participants see.]]"],
        outcomes=["Understanding of UK clinical practice and governance", "Insight into UK patient pathways", "[[Further outcomes]]"],
        faqs=[("What do I need to take part?", "[[e.g. a computer with a stable internet connection, a set English level.]]")],
    ),
    dict(
        slug="medical-student-camp", cat="clinical",
        title="Medical Student Camp",
        short="A short programme in London that introduces medical students to UK healthcare and medical education.",
        who="Medical students who want to experience UK healthcare and medical education.",
        fmt="In person, London", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["[[Describe the camp: activities, visits, teaching, and accommodation.]]"],
        outcomes=["[[Outcome]]", "[[Outcome]]"],
        faqs=[("Is there a minimum age?", "[[Answer]]")],
    ),
    # --- Medical English --------------------------------------------------
    dict(
        slug="oet-preparation", cat="english",
        title="OET preparation",
        short="Prepare for the Occupational English Test, the English exam designed for healthcare professionals.",
        who="Doctors and nurses who need an OET result to register or work in an English-speaking country.",
        fmt="Online", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=[
            "The Occupational English Test (OET) is an English language test designed for healthcare professionals. Many regulators and employers in English-speaking countries accept it as proof of English for registration and employment.",
            "Our course covers all four parts of the test (listening, reading, writing and speaking) using real healthcare scenarios, with practice tests and feedback from experienced tutors.",
        ],
        outcomes=["Familiarity with every part of the OET", "Clinical writing practice, including referral letters", "Speaking practice through role-plays with patients", "Full practice tests with feedback"],
        faqs=[("Which OET grade do I need?", "This depends on the regulator or employer. Check their current requirements before you book the test."), ("Do you book the exam for me?", "[[Answer]]")],
    ),
    dict(
        slug="ielts-preparation", cat="english",
        title="IELTS preparation",
        short="Structured preparation for the IELTS Academic test, with a focus on healthcare professionals.",
        who="Healthcare professionals who need an IELTS score for study, registration or work.",
        fmt="Online", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["Our IELTS course builds the skills and exam technique you need for all four parts of the test, with practice tests and personal feedback."],
        outcomes=["Exam technique for listening, reading, writing and speaking", "Practice tests with feedback", "[[Further outcomes]]"],
        faqs=[("Which score do I need?", "This depends on your university, regulator or employer. Check their current requirements.")],
    ),
    dict(
        slug="english-for-doctors", cat="english",
        title="English for doctors",
        short="The English doctors need for consultations, history taking, handovers and clinical writing.",
        who="Doctors whose first language is not English.",
        fmt="Online", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["Communicating accurately and effectively is critical to patients' safety, care and wellbeing. This course teaches the English doctors use every day, from taking a history and explaining a diagnosis to handing over to colleagues and writing clinical notes."],
        outcomes=["Confident history taking and patient explanations", "Clear handovers and case presentations", "Accurate clinical notes and letters", "[[Further outcomes]]"],
        faqs=[("What level of English do I need to start?", "[[e.g. CEFR B1 or above. You can check your level with our free English level check.]]")],
    ),
    dict(
        slug="english-for-nurses", cat="english",
        title="English for nurses",
        short="Practical English for patient care, handovers, care plans and working in a nursing team.",
        who="Nurses whose first language is not English.",
        fmt="Online", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["This course teaches the English nurses use on the ward: talking with patients and families, handing over, writing care plans and working with the wider team."],
        outcomes=["Clear communication with patients and families", "Accurate handovers and nursing notes", "[[Further outcomes]]"],
        faqs=[("What level of English do I need to start?", "[[Answer]]")],
    ),
    dict(
        slug="english-for-gps", cat="english",
        title="English for GPs",
        short="English for primary care: consultations, telephone triage, referrals and patient education.",
        who="General practitioners whose first language is not English.",
        fmt="Online", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["This course focuses on the language of primary care, including face-to-face and telephone consultations, referral letters and explaining treatment to patients."],
        outcomes=["Structured, patient-centred consultations", "Clear referral letters", "[[Further outcomes]]"],
        faqs=[("What level of English do I need to start?", "[[Answer]]")],
    ),
    dict(
        slug="english-for-radiography", cat="english",
        title="English for radiography",
        short="The English radiographers need to explain procedures, reassure patients and report clearly.",
        who="Radiographers and imaging professionals whose first language is not English.",
        fmt="Online", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["[[Describe the course content.]]"],
        outcomes=["Clear explanations of imaging procedures", "[[Further outcomes]]"],
        faqs=[("What level of English do I need to start?", "[[Answer]]")],
    ),
    dict(
        slug="english-for-pandemics", cat="english",
        title="English for pandemics",
        short="The vocabulary and communication skills needed for infectious disease and public health emergencies.",
        who="Healthcare professionals working in infection control, emergency care or public health.",
        fmt="Online", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["[[Describe the course content.]]"],
        outcomes=["[[Outcome]]", "[[Outcome]]"],
        faqs=[("What level of English do I need to start?", "[[Answer]]")],
    ),
    dict(
        slug="medical-terminology", cat="english",
        title="Medical terminology",
        short="Build a solid foundation in English medical vocabulary across body systems and specialties.",
        who="Healthcare professionals and students who want to strengthen their medical vocabulary in English.",
        fmt="Online", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["[[Describe the course content.]]"],
        outcomes=["Understanding of how medical terms are built", "Vocabulary across the main body systems", "[[Further outcomes]]"],
        faqs=[("Is this suitable for beginners?", "[[Answer]]")],
    ),
    dict(
        slug="medical-academic-writing", cat="english",
        title="Medical academic writing",
        short="Write clear, well-structured essays, reports and dissertations in English for postgraduate study.",
        who="Healthcare professionals preparing for, or already on, an English-language postgraduate course.",
        fmt="Online", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["[[Describe the course content.]]"],
        outcomes=["Clear academic structure and style", "Correct referencing and use of sources", "[[Further outcomes]]"],
        faqs=[("Is this linked to a university course?", "[[Answer]]")],
    ),
    dict(
        slug="writing-for-publication", cat="english",
        title="Writing for publication",
        short="Prepare research papers and case reports for submission to English-language medical journals.",
        who="Clinicians and researchers who want to publish in international journals.",
        fmt="Online", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["[[Describe the course content.]]"],
        outcomes=["Understanding of journal article structure", "Writing a clear abstract", "Responding to peer review", "[[Further outcomes]]"],
        faqs=[("Will you edit my paper?", "[[Answer]]")],
    ),
    dict(
        slug="english-level-check", cat="english",
        title="English level check",
        short="Find out your current level of English so you can choose the right course.",
        who="Anyone who is unsure which of our English courses suits them.",
        fmt="Online", length="[[e.g. 30 minutes]]", price="[[Free / price]]", start="Any time",
        overview=["[[Describe how the level check works and what you receive afterwards.]]"],
        outcomes=["Your current English level", "A recommended course"],
        faqs=[("How long does it take?", "[[Answer]]")],
    ),
    # --- Professional development ----------------------------------------
    dict(
        slug="leadership-in-healthcare", cat="professional",
        title="Leadership in healthcare",
        short="An online course with lectures from UCL academics, built around real situations healthcare leaders face.",
        who="Healthcare professionals who lead, or are preparing to lead, teams and services.",
        fmt="Online lectures", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["This course is designed for healthcare professionals and takes a practical, real-world approach to leadership. Lectures are delivered online by academics from University College London (UCL)."],
        outcomes=["Leadership approaches suited to healthcare", "Managing teams and change", "[[Further outcomes]]"],
        faqs=[("Will I receive a certificate?", "[[Answer]]")],
    ),
    dict(
        slug="elderly-care-training", cat="professional",
        title="Elderly care training",
        short="Skills and knowledge for the safe, effective care of older people.",
        who="Doctors, nurses and care workers who work with older people.",
        fmt="Online", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["This course gives healthcare professionals and care workers the skills and knowledge to care for older people effectively."],
        outcomes=["Assessing the needs of older people", "Managing common conditions in later life", "[[Further outcomes]]"],
        faqs=[("Is this suitable for care workers as well as clinicians?", "[[Answer]]")],
    ),
    dict(
        slug="ai-in-healthcare", cat="professional",
        title="AI in healthcare",
        short="Understand how artificial intelligence is used in healthcare today, and how to use it safely.",
        who="Clinicians and healthcare managers who want to understand and evaluate AI tools.",
        fmt="[[Format]]", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["[[Describe the course content.]]"],
        outcomes=["[[Outcome]]", "[[Outcome]]"],
        faqs=[("Do I need a technical background?", "[[Answer]]")],
    ),
    dict(
        slug="it-in-healthcare", cat="professional",
        title="IT in healthcare",
        short="The digital systems behind modern healthcare, from electronic patient records to data security.",
        who="Healthcare professionals and managers working with digital health systems.",
        fmt="[[Format]]", length="[[Length]]", price=TBC_PRICE, start=TBC_DATES,
        overview=["[[Describe the course content.]]"],
        outcomes=["[[Outcome]]", "[[Outcome]]"],
        faqs=[("Do I need a technical background?", "[[Answer]]")],
    ),
]

ORG_SERVICES = [
    ("hospital-partnerships", "Hospital partnerships",
     "Our partnership programme gives hospitals access to medical conferences, medical devices and consultancy, so your teams stay up to date with advances in medicine and can draw on expert guidance."),
    ("managed-services", "Managed healthcare services",
     "Flexible, managed support that helps hospitals, institutions and organisations improve healthcare outcomes and achieve lasting value, backed by our consultancy expertise."),
    ("medical-conferences", "Medical conferences",
     "We help you plan and run successful medical conferences, from logistics and speaker management to attendee engagement."),
    ("consultancy", "Consultancy",
     "Practical guidance on the challenges healthcare organisations face, from strategic planning to improving day-to-day operations."),
    ("staff-training", "Staff training and exchanges",
     "Tailored training, observerships and exchange programmes for groups of clinicians from your organisation."),
    ("procurement", "Procurement and medical technology",
     "Access to quality medical supplies, equipment and technology at competitive prices, with support through the procurement process."),
]

TEAM = [
    ("Craig Dookie", "CEO and Founder"),
    ("Dr Burak Salgin", "Academic and Medical Advisor"),
    ("Hui Chen", "Projects Manager"),
    ("Theresa Ma", "Healthcare Partnerships"),
    ("Tina Qu", "Executive Assistant"),
    ("Meili Chen", "Administration (China)"),
    ("Del Leong", "Brand and Design (ONDA)"),
]

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
e = html.escape


def tbc(text: str) -> str:
    """Turn [[placeholder]] into a highlighted <mark>."""
    return re.sub(r"\[\[(.+?)\]\]", r'<mark class="tbc" title="To be confirmed">\1</mark>', text)


def plain(text: str) -> str:
    """Placeholder text with markers removed, for meta tags."""
    return re.sub(r"\[\[(.+?)\]\]", r"\1", text)


def course_url(c, prefix=""):
    return f"{prefix}courses/{c['slug']}.html"


def chat_buttons(p=""):
    wa = CONFIG["whatsapp"]
    if wa:
        wa_link = f'<a class="chat chat-wa" href="https://wa.me/{wa}" target="_blank" rel="noopener">WhatsApp us</a>'
    else:
        wa_link = '<span class="chat chat-wa">WhatsApp: [[number]]</span>'
    return (f'<div class="chat-buttons">{wa_link}'
            f'<span class="chat chat-wc">WeChat ID: {CONFIG["wechat_id"]}</span></div>')


def enquiry_form(p="", preselect="", enquirer="individual", heading="Send us an enquiry", compact=False):
    opts = ['<option value="">Please choose…</option>']
    for key, label, _ in CATEGORIES:
        opts.append(f'<optgroup label="{e(label)}">')
        for c in COURSES:
            if c["cat"] == key:
                sel = " selected" if c["slug"] == preselect else ""
                opts.append(f'<option value="{c["slug"]}"{sel}>{e(plain(c["title"]))}</option>')
        opts.append("</optgroup>")
    opts.append('<optgroup label="For organisations">')
    for slug, label, _ in ORG_SERVICES:
        sel = " selected" if slug == preselect else ""
        opts.append(f'<option value="{slug}"{sel}>{e(label)}</option>')
    opts.append("</optgroup>")
    opts.append('<option value="other">Something else</option>')
    fid = "f-" + (preselect or "main")
    ind = " checked" if enquirer == "individual" else ""
    org = " checked" if enquirer == "organisation" else ""
    return f"""
<div class="form-box" id="enquire">
  <h2>{heading}</h2>
  <p class="meta">We reply within [[two working days]]. Fields marked <span class="req">*</span> are required.</p>
  <form class="form enquiry" data-email="{CONFIG['email']}" data-endpoint="{CONFIG['form_endpoint']}" novalidate>
    <fieldset style="border:0;padding:0;margin:0">
      <legend class="sr" style="font-weight:600;color:var(--navy);font-size:.92rem;margin-bottom:6px">I am</legend>
      <label class="check"><input type="radio" name="enquirer" value="individual"{ind}> A healthcare professional or student</label>
      <label class="check"><input type="radio" name="enquirer" value="organisation"{org}> Contacting on behalf of an organisation</label>
    </fieldset>
    <div class="row">
      <div><label for="{fid}-name">Full name <span class="req">*</span></label><input id="{fid}-name" name="name" autocomplete="name" required></div>
      <div><label for="{fid}-email">Email <span class="req">*</span></label><input id="{fid}-email" name="email" type="email" autocomplete="email" required></div>
    </div>
    <div class="row">
      <div><label for="{fid}-phone">Phone or WhatsApp</label><input id="{fid}-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div><label for="{fid}-country">Country</label><input id="{fid}-country" name="country" autocomplete="country-name"></div>
    </div>
    <div class="row">
      <div><label for="{fid}-role">Profession or organisation</label><input id="{fid}-role" name="role" placeholder="e.g. Cardiologist, or hospital name"></div>
      <div><label for="{fid}-interest">I'm interested in <span class="req">*</span></label><select id="{fid}-interest" name="interest" required>{''.join(opts)}</select></div>
    </div>
    <div><label for="{fid}-msg">Your message</label><textarea id="{fid}-msg" name="message" placeholder="Tell us about your plans, preferred dates and any questions."></textarea></div>
    <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
    <label class="check"><input type="checkbox" name="consent" required> <span>I agree that London Medical Exchange may use these details to reply to my enquiry, as described in the <a href="{p}privacy.html">privacy policy</a>. <span class="req">*</span></span></label>
    <div><button class="btn btn-primary" type="submit">Send enquiry</button></div>
    <p class="form-status" role="status" aria-live="polite"></p>
  </form>
</div>"""


def header(p, active):
    links = []
    for label, href in NAV:
        cur = ' aria-current="page"' if href == active else ""
        links.append(f'<a href="{p}{href}"{cur}>{label}</a>')
    links.append(f'<a class="btn btn-primary" href="{p}contact.html">Enquire</a>')
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="{p}index.html" aria-label="London Medical Exchange home">London Medical Exchange<span>Education · Healthcare</span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">{''.join(links)}</nav>
  </div>
</header>"""


def footer(p):
    cats = "".join(
        f'<li><a href="{p}courses.html#{k}">{e(label)}</a></li>' for k, label, _ in CATEGORIES)
    orgs = "".join(
        f'<li><a href="{p}organisations.html#{s}">{e(l)}</a></li>' for s, l, _ in ORG_SERVICES[:4])
    c = CONFIG
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <h2>London Medical Exchange</h2>
        <p>Training, clinical experience and partnerships that connect healthcare professionals around the world with UK healthcare.</p>
        {chat_buttons(p)}
      </div>
      <div><h2>Courses</h2><ul>{cats}<li><a href="{p}observerships.html">Observerships</a></li></ul></div>
      <div><h2>For organisations</h2><ul>{orgs}</ul></div>
      <div>
        <h2>Contact</h2>
        <address>
          One Ariel Way, White City<br>London W12 7SL<br>United Kingdom<br><br>
          <a href="tel:{c['phone_link']}">{c['phone']}</a><br>
          <a href="mailto:{c['email']}">{c['email']}</a>
        </address>
        <ul style="margin-top:14px"><li><a href="{c['linkedin']}" rel="noopener">LinkedIn</a></li><li><a href="{c['youtube']}" rel="noopener">YouTube</a></li></ul>
      </div>
    </div>
    <div class="footer-legal">
      <p>© {c['year']} {c['legal_name']}. Registered in England and Wales, company number {c['company_number']}. Registered office: {c['registered_office']}. ICO registration: {c['ico_number']}.</p>
      <p><a href="{p}privacy.html">Privacy</a> · <a href="{p}cookies.html">Cookies</a> · <a href="{p}terms.html">Terms</a></p>
    </div>
  </div>
</footer>"""


def page(path, title, description, body, active="", canonical=None):
    depth = path.count("/")
    p = "../" * depth
    url = f"{CONFIG['site_url']}/{canonical if canonical is not None else path}"
    full_title = title if title.startswith("London Medical Exchange") else f"{title} | London Medical Exchange"
    doc = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(plain(full_title))}</title>
<meta name="description" content="{e(plain(description))}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="London Medical Exchange">
<meta property="og:title" content="{e(plain(full_title))}">
<meta property="og:description" content="{e(plain(description))}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{p}assets/site.css">
</head>
<body>
{header(p, active)}
<main id="main">
{body}
</main>
{footer(p)}
<script src="{p}assets/site.js" defer></script>
</body>
</html>
"""
    dest = OUT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(tbc(doc), encoding="utf-8")


def cta_band(p, title="Not sure which programme is right for you?",
             text="Tell us about your experience and goals, and we'll recommend the best route.",
             enquirer="individual"):
    return f"""<section class="cta-band"><div class="wrap">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="actions"><a class="btn btn-light" href="{p}contact.html?type={enquirer}">Send an enquiry</a>
  <a class="btn btn-outline-light" href="tel:{CONFIG['phone_link']}">Call {CONFIG['phone']}</a></div>
</div></section>"""


def course_card(c, p=""):
    return f"""<a class="card card-link" href="{p}{course_url(c)}">
  <h3>{e(plain(c['title']))}</h3>
  <p class="meta">{tbc(e(c['fmt']))} · {tbc(e(c['length']))}</p>
  <p>{e(c['short'])}</p>
  <span class="more">Course details</span>
</a>"""


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
def build_home():
    featured = [c for c in COURSES if c["slug"] in (
        "medical-observership", "postgraduate-courses", "oet-preparation",
        "english-for-doctors", "leadership-in-healthcare", "elderly-care-training")]
    cards = "".join(f'<div class="card"><span class="tag">{e(next(l for k,l,_ in CATEGORIES if k==c["cat"]))}</span>'
                    f'<h3>{e(c["title"])}</h3><p>{e(c["short"])}</p>'
                    f'<a class="more" href="{course_url(c)}">Course details</a></div>' for c in featured)
    body = f"""
<section class="hero"><div class="wrap">
  <p class="eyebrow">London Medical Exchange</p>
  <h1>Train, observe and grow your career with UK healthcare</h1>
  <p class="lead">We help doctors, nurses and healthcare professionals from around the world gain UK clinical experience, medical English and postgraduate qualifications. We also partner with hospitals and organisations to train their teams.</p>
  <div class="actions">
    <a class="btn btn-light" href="courses.html">Explore courses</a>
    <a class="btn btn-outline-light" href="organisations.html">For hospitals and organisations</a>
  </div>
</div></section>

<section class="block paths"><div class="wrap">
  <div class="grid grid-2">
    <div class="card">
      <p class="eyebrow">For individuals</p>
      <h2>I'm a healthcare professional</h2>
      <p>Build the experience, language and qualifications you need for an international career.</p>
      <ul>
        <li>Clinical observerships in London</li>
        <li>Medical English, OET and IELTS preparation</li>
        <li>Online postgraduate courses (MSc, PGDip, PGCert)</li>
        <li>Leadership, elderly care and digital health courses</li>
      </ul>
      <p style="margin-top:auto"><a class="btn btn-primary" href="courses.html">Find a course</a></p>
    </div>
    <div class="card card-navy">
      <p class="eyebrow">For organisations</p>
      <h2>I represent a hospital or organisation</h2>
      <p>Work with us to develop your people, run events and access UK expertise.</p>
      <ul>
        <li>Hospital partnerships</li>
        <li>Group training and clinical exchanges</li>
        <li>Medical conference planning</li>
        <li>Consultancy, procurement and medical technology</li>
      </ul>
      <p style="margin-top:auto"><a class="btn btn-light" href="organisations.html">See our services</a></p>
    </div>
  </div>
</div></section>

<section class="block alt"><div class="wrap">
  <h2>Popular programmes</h2>
  <p class="section-intro">Every course page sets out who it's for, how long it takes, how it's delivered, what it costs and when it starts.</p>
  <div class="grid grid-3">{cards}</div>
  <p style="margin-top:32px"><a class="btn btn-ghost" href="courses.html">See all courses</a></p>
</div></section>

<section class="block"><div class="wrap">
  <h2>How it works</h2>
  <p class="section-intro">From first enquiry to your certificate, one team supports you in London and Shanghai.</p>
  <ol class="steps grid grid-4">
    <li><h3>Tell us your goals</h3><p>Send an enquiry or message us on WhatsApp or WeChat.</p></li>
    <li><h3>Get a recommendation</h3><p>We suggest the right course or placement and explain costs and dates.</p></li>
    <li><h3>Apply and prepare</h3><p>We help with your application, documents and, for London programmes, visa letters and accommodation.</p></li>
    <li><h3>Learn and complete</h3><p>Study online or in London, with support throughout, and receive your certificate.</p></li>
  </ol>
</div></section>

{cta_band('')}
"""
    page("index.html", "London Medical Exchange | UK healthcare training and clinical experience",
         "Clinical observerships in London, medical English, OET and IELTS preparation, and online postgraduate courses for international healthcare professionals. Partnerships for hospitals and organisations.",
         body)


def build_courses():
    groups = []
    for key, label, intro in CATEGORIES:
        cards = "".join(course_card(c) for c in COURSES if c["cat"] == key)
        groups.append(f"""<div class="course-group" id="{key}">
  <h2>{e(label)}</h2><p>{e(intro)}</p>
  <div class="grid grid-3">{cards}</div></div>""")
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>Courses</h1>
  <p class="lead">Postgraduate study, clinical experience, medical English and professional development for healthcare professionals worldwide.</p>
</div></section>
<section class="block"><div class="wrap">{''.join(groups)}</div></section>
{cta_band('')}
"""
    page("courses.html", "Courses",
         "All London Medical Exchange courses: online postgraduate study, medical observerships, medical English, OET, IELTS and professional development for healthcare professionals.",
         body, active="courses.html")


def build_course(c):
    p = "../"
    cat_label = next(l for k, l, _ in CATEGORIES if k == c["cat"])
    overview = "".join(f"<p>{e(t)}</p>" for t in c["overview"])
    outcomes = "".join(f"<li>{e(t)}</li>" for t in c["outcomes"])
    included = ""
    if c.get("included"):
        items = "".join(f"<li>{e(t)}</li>" for t in c["included"])
        included = f'<div class="course-section"><h2>What\'s included</h2><ul class="ticks cols-2">{items}</ul></div>'
    faqs = "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in c["faqs"])
    related = [x for x in COURSES if x["cat"] == c["cat"] and x["slug"] != c["slug"]][:3]
    rel = "".join(course_card(x, p) for x in related)
    rel_html = f'<section class="block alt"><div class="wrap"><h2>Related courses</h2><div class="grid grid-3">{rel}</div></div></section>' if related else ""
    body = f"""
<section class="page-head"><div class="wrap">
  <p class="crumbs"><a href="{p}courses.html">Courses</a> › <a href="{p}courses.html#{c['cat']}">{e(cat_label)}</a></p>
  <h1>{e(c['title'])}</h1>
  <p class="lead">{e(c['short'])}</p>
</div></section>
<section class="block"><div class="wrap course-layout">
  <div>
    <div class="course-section"><h2>Who it's for</h2><p>{e(c['who'])}</p></div>
    <div class="course-section"><h2>About the course</h2>{overview}</div>
    <div class="course-section"><h2>What you'll gain</h2><ul class="ticks">{outcomes}</ul></div>
    {included}
    <div class="course-section"><h2>Frequently asked questions</h2>{faqs}</div>
    {enquiry_form(p, preselect=c['slug'], heading='Apply or ask a question')}
  </div>
  <aside class="facts" aria-label="Course summary">
    <dl>
      <dt>Format</dt><dd>{e(c['fmt'])}</dd>
      <dt>Length</dt><dd>{e(c['length'])}</dd>
      <dt>Price</dt><dd>{e(c['price'])}</dd>
      <dt>Starts</dt><dd>{e(c['start'])}</dd>
    </dl>
    <a class="btn btn-primary" href="#enquire">Apply or enquire</a>
    {chat_buttons(p)}
  </aside>
</div></section>
{rel_html}
"""
    page(f"courses/{c['slug']}.html", plain(c["title"]), c["short"] + " " + plain(c["who"]), body,
         active="observerships.html" if c["cat"] == "clinical" else "courses.html")


def build_observerships():
    obs = next(c for c in COURSES if c["slug"] == "medical-observership")
    cards = "".join(course_card(c) for c in COURSES if c["cat"] == "clinical")
    inc = "".join(f"<li>{e(t)}</li>" for t in obs["included"])
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>Clinical observerships</h1>
  <p class="lead">Experience UK healthcare from the inside. Observe UK doctors and nurses in your specialty, learn how the NHS manages patients, and build international connections.</p>
</div></section>
<section class="block"><div class="wrap">
  <h2>Choose your programme</h2>
  <div class="grid grid-3">{cards}</div>
</div></section>
<section class="block alt"><div class="wrap">
  <div class="grid grid-2">
    <div>
      <h2>We take care of the details</h2>
      <p>For London placements, our team arranges everything around your clinical time, so you can focus on learning.</p>
      <ul class="ticks">{inc}</ul>
    </div>
    <div>
      <h2>How it works</h2>
      <ol class="steps" style="display:grid;gap:28px">
        <li><h3>Enquire</h3><p>Tell us your specialty, experience and preferred dates.</p></li>
        <li><h3>Match and apply</h3><p>We match you with a UK clinical partner and help with your documents and visa letter.</p></li>
        <li><h3>Arrive in London</h3><p>We meet you at the airport and take you to your accommodation.</p></li>
        <li><h3>Observe, present and graduate</h3><p>Finish with a 15-minute presentation and a certificate from the host hospital.</p></li>
      </ol>
    </div>
  </div>
</div></section>
{cta_band('', 'Ready to plan your observership?', 'Tell us your specialty and preferred dates and we will confirm availability.')}
"""
    page("observerships.html", "Clinical observerships in London",
         "Medical observerships in London for international doctors and nurses, with accommodation, visa letter, airport transfer and 24/7 support included. Online observerships also available.",
         body, active="observerships.html")


def build_orgs():
    cards = "".join(f'<div class="card" id="{s}"><h3>{e(l)}</h3><p>{e(t)}</p>'
                    f'<a class="more" href="contact.html?type=organisation&amp;course={s}">Discuss your needs</a></div>'
                    for s, l, t in ORG_SERVICES)
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>For hospitals and organisations</h1>
  <p class="lead">We help hospitals, universities and healthcare organisations develop their people, share knowledge with UK healthcare and run successful events.</p>
</div></section>
<section class="block"><div class="wrap">
  <div class="grid grid-3">{cards}</div>
</div></section>
<section class="block alt"><div class="wrap">
  <h2>How we work with you</h2>
  <ol class="steps grid grid-4">
    <li><h3>Discovery call</h3><p>We learn about your organisation, goals and timescales.</p></li>
    <li><h3>Proposal</h3><p>We put together a tailored plan, costs and schedule.</p></li>
    <li><h3>Delivery</h3><p>Our teams in London and Shanghai manage delivery from start to finish.</p></li>
    <li><h3>Review</h3><p>We review the results with you and plan next steps.</p></li>
  </ol>
</div></section>
<section class="block"><div class="wrap" style="max-width:820px">
  {enquiry_form('', enquirer='organisation', heading='Talk to our partnerships team')}
</div></section>
"""
    page("organisations.html", "For hospitals and organisations",
         "Hospital partnerships, managed healthcare services, group training, medical conference planning, consultancy and procurement from London Medical Exchange.",
         body, active="organisations.html")


def build_about():
    team = "".join(f"<li><strong>{e(n)}</strong><span>{e(r)}</span></li>" for n, r in TEAM)
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>About London Medical Exchange</h1>
  <p class="lead">We connect healthcare professionals and organisations around the world with UK healthcare expertise, through education, clinical experience and partnerships.</p>
</div></section>
<section class="block"><div class="wrap">
  <div class="grid grid-2">
    <div>
      <h2>What we do</h2>
      <p>We believe that by sharing knowledge, resources and best practice, we can work together to create a healthier world for all.</p>
      <p>For individual professionals, we offer clinical observerships in London, medical English and exam preparation, online postgraduate courses and professional development.</p>
      <p>For hospitals and organisations, we provide partnerships, group training, conference planning, consultancy and procurement support.</p>
    </div>
    <div>
      <h2>Our offices</h2>
      <div class="office" style="margin-bottom:24px">
        <h3>London, United Kingdom</h3>
        <address>One Ariel Way, White City<br>London W12 7SL<br><a href="tel:{CONFIG['phone_link']}">{CONFIG['phone']}</a><br><a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a></address>
      </div>
      <div class="office">
        <h3>Shanghai, China</h3>
        <address>3288, Building 5, No. 59 Xi North Road<br>Luxiang, Jinshan District, Shanghai<br><a href="mailto:{CONFIG['china_email']}">{CONFIG['china_email']}</a></address>
      </div>
    </div>
  </div>
</div></section>
<section class="block alt"><div class="wrap">
  <h2>Our team</h2>
  <ul class="team">{team}</ul>
</div></section>
{cta_band('')}
"""
    page("about.html", "About us",
         "London Medical Exchange connects healthcare professionals and organisations worldwide with UK healthcare, through education, clinical experience and partnerships. Offices in London and Shanghai.",
         body, active="about.html")


def build_contact():
    body = f"""
<section class="page-head"><div class="wrap">
  <h1>Contact us</h1>
  <p class="lead">Send us an enquiry, call, or message us on WhatsApp or WeChat. We reply within [[two working days]].</p>
</div></section>
<section class="block"><div class="wrap course-layout">
  <div>{enquiry_form('', heading='Send an enquiry')}</div>
  <aside class="facts" aria-label="Contact details">
    <h2 style="font-size:1.2rem">Talk to us</h2>
    <p><strong>Phone</strong><br><a href="tel:{CONFIG['phone_link']}">{CONFIG['phone']}</a><br><span class="meta">[[Opening hours, e.g. Mon–Fri, 9am–5:30pm UK time]]</span></p>
    <p><strong>Email</strong><br><a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a></p>
    <p><strong>Messaging</strong></p>
    {chat_buttons('')}
    <hr style="border:0;border-top:1px solid var(--line);margin:24px 0">
    <div class="office" style="margin-bottom:20px"><h3>London</h3><address>One Ariel Way, White City<br>London W12 7SL<br>United Kingdom</address></div>
    <div class="office"><h3>Shanghai</h3><address>3288, Building 5, No. 59 Xi North Road<br>Luxiang, Jinshan District<br>Shanghai, China<br><a href="mailto:{CONFIG['china_email']}">{CONFIG['china_email']}</a></address></div>
  </aside>
</div></section>
"""
    page("contact.html", "Contact us",
         "Contact London Medical Exchange in London or Shanghai by enquiry form, phone, email, WhatsApp or WeChat.",
         body, active="contact.html")


LEGAL_NOTICE = ('<p class="notice"><strong>Draft for review.</strong> This page is a starting template. '
                'Please have it checked by a qualified adviser and complete the highlighted details before publishing.</p>')


def build_privacy():
    c = CONFIG
    body = f"""
<section class="page-head"><div class="wrap"><h1>Privacy policy</h1>
<p class="lead">How we collect, use and protect your personal information.</p></div></section>
<section class="block"><div class="wrap prose">
{LEGAL_NOTICE}
<p>Last updated: [[date]]</p>
<h2>Who we are</h2>
<p>{c['legal_name']} ("London Medical Exchange", "we", "us") is the controller of your personal data. We are registered in England and Wales under company number {c['company_number']}, and our registered office is {c['registered_office']}. We are registered with the Information Commissioner's Office (ICO) under number {c['ico_number']}.</p>
<p>Contact us about privacy at <a href="mailto:{c['email']}">{c['email']}</a> or by post to our registered office.</p>
<h2>What we collect</h2>
<ul>
<li><strong>Enquiry details:</strong> your name, email, phone or WhatsApp number, country, profession or organisation, the programme you are interested in and your message.</li>
<li><strong>Application details:</strong> for courses and observerships, information such as your qualifications, CV, professional registration, passport details for visa letters, and emergency contacts. [[Confirm the full list.]]</li>
<li><strong>Special category data:</strong> where needed for a placement, health information such as vaccination records. We only collect this with your explicit consent or where the law allows. [[Confirm.]]</li>
<li><strong>Payment details:</strong> [[how payments are taken and by whom]].</li>
</ul>
<h2>How we use it and our legal basis</h2>
<table>
<tr><th>Purpose</th><th>Legal basis</th></tr>
<tr><td>Replying to your enquiry</td><td>Legitimate interests, or steps taken at your request before entering a contract</td></tr>
<tr><td>Processing your application and delivering your course or placement</td><td>Contract</td></tr>
<tr><td>Arranging accommodation, visa letters and travel</td><td>Contract</td></tr>
<tr><td>Sending news about our courses</td><td>Consent, which you can withdraw at any time</td></tr>
<tr><td>Keeping financial and legal records</td><td>Legal obligation</td></tr>
</table>
<h2>Who we share it with</h2>
<p>We share your information only where necessary, with: our UK clinical and academic partners, for your placement or course; accommodation and transport providers; our office in Shanghai; and service providers who help us run our business, such as email and IT providers. [[List key processors.]] We never sell your data.</p>
<h2>International transfers</h2>
<p>Because we operate in the UK and China, your data may be transferred between them. Where we transfer data outside the UK, we use appropriate safeguards such as the UK International Data Transfer Agreement. [[Confirm with your adviser, including any requirements under Chinese data protection law.]]</p>
<h2>How long we keep it</h2>
<p>We keep enquiry details for [[x months]] and application and course records for [[x years]], unless the law requires us to keep them longer.</p>
<h2>Your rights</h2>
<p>You have the right to access, correct or delete your data, to restrict or object to how we use it, to data portability, and to withdraw consent at any time. To use these rights, email <a href="mailto:{c['email']}">{c['email']}</a>.</p>
<p>If you are unhappy with how we handle your data, you can complain to the Information Commissioner's Office at <a href="https://ico.org.uk/make-a-complaint/" rel="noopener">ico.org.uk</a>.</p>
<h2>Cookies</h2>
<p>See our <a href="cookies.html">cookie policy</a>.</p>
</div></section>"""
    page("privacy.html", "Privacy policy",
         "How London Medical Exchange collects, uses and protects your personal information, and your rights under UK data protection law.", body)


def build_cookies():
    body = f"""
<section class="page-head"><div class="wrap"><h1>Cookie policy</h1>
<p class="lead">How this website uses cookies and similar technologies.</p></div></section>
<section class="block"><div class="wrap prose">
{LEGAL_NOTICE}
<p>Last updated: [[date]]</p>
<h2>What cookies are</h2>
<p>Cookies are small files stored on your device when you visit a website. Some are essential for the site to work; others help the owner understand how the site is used or show you advertising.</p>
<h2>Cookies we use</h2>
<p>This website currently uses <strong>no cookies</strong> and no analytics or advertising tracking.</p>
<p>If we add analytics, embedded videos or marketing tools in future, we will update this page and ask for your consent before setting any non-essential cookies, as required by the Privacy and Electronic Communications Regulations (PECR).</p>
<h2>Managing cookies</h2>
<p>You can block or delete cookies in your browser settings. See your browser's help pages for instructions.</p>
<h2>Contact</h2>
<p>Questions? Email <a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a>.</p>
</div></section>"""
    page("cookies.html", "Cookie policy", "How the London Medical Exchange website uses cookies.", body)


def build_terms():
    c = CONFIG
    body = f"""
<section class="page-head"><div class="wrap"><h1>Terms and conditions</h1>
<p class="lead">Terms for using this website and booking our courses and programmes.</p></div></section>
<section class="block"><div class="wrap prose">
{LEGAL_NOTICE}
<p>Last updated: [[date]]</p>
<h2>About us</h2>
<p>This website is operated by {c['legal_name']}, registered in England and Wales under company number {c['company_number']}, with its registered office at {c['registered_office']}.</p>
<h2>Using this website</h2>
<p>We make every effort to keep the information on this website accurate and up to date, but course details, dates and prices may change. Your booking confirmation sets out the details that apply to you.</p>
<p>All content on this website belongs to us or our licensors. You may view and print it for personal use, but not copy or republish it without our permission.</p>
<h2>Bookings and payment</h2>
<p>[[Explain how a booking is confirmed, deposits, payment deadlines and accepted payment methods.]]</p>
<h2>Cancellations and refunds</h2>
<p>[[Set out your cancellation and refund policy, including the 14-day cancellation right for online purchases by consumers where it applies, and what happens if a visa is refused.]]</p>
<h2>Observerships</h2>
<p>Observerships are observational only. Participants do not provide clinical care and must follow the host organisation's policies at all times. [[Add conduct, insurance and placement-change terms.]]</p>
<h2>Our liability</h2>
<p>[[Liability terms, to be written with your legal adviser.]]</p>
<h2>Law</h2>
<p>These terms are governed by the law of England and Wales.</p>
<h2>Contact</h2>
<p><a href="mailto:{c['email']}">{c['email']}</a> · <a href="tel:{c['phone_link']}">{c['phone']}</a></p>
</div></section>"""
    page("terms.html", "Terms and conditions",
         "Terms and conditions for using the London Medical Exchange website and booking courses and observerships.", body)


def build_404():
    body = """
<section class="page-head"><div class="wrap"><h1>Page not found</h1>
<p class="lead">Sorry, we couldn't find that page. It may have moved as part of our new website.</p></div></section>
<section class="block"><div class="wrap"><p><a class="btn btn-primary" href="/index.html">Go to the home page</a> <a class="btn btn-ghost" href="/courses.html">See all courses</a></p></div></section>"""
    page("404.html", "Page not found", "This page could not be found.", body)


def build_sitemap():
    pages = ["", "courses.html", "observerships.html", "organisations.html", "about.html",
             "contact.html", "privacy.html", "cookies.html", "terms.html"]
    pages += [course_url(c) for c in COURSES]
    urls = "".join(f"<url><loc>{CONFIG['site_url']}/{p}</loc></url>" for p in pages)
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {CONFIG['site_url']}/sitemap.xml\n")
    # Apache settings (used by Cloudways and most shared hosting).
    (OUT / ".htaccess").write_text(
        "ErrorDocument 404 /404.html\n"
        "DirectoryIndex index.html\n"
        "Options -Indexes\n"
    )


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")
    build_home()
    build_courses()
    build_observerships()
    build_orgs()
    build_about()
    build_contact()
    build_privacy()
    build_cookies()
    build_terms()
    build_404()
    for c in COURSES:
        build_course(c)
    build_sitemap()
    n = len(list(OUT.rglob("*.html")))
    print(f"Built {n} pages into {OUT}")


if __name__ == "__main__":
    main()
