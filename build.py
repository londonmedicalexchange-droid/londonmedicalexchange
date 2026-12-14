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
    ("Consultancy", "consultancy.html"),
    ("Education and training", "education.html"),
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

# ---------------------------------------------------------------------------
# Consultancy services. Each has its own section on consultancy.html.
# ---------------------------------------------------------------------------
CONSULTANCY = [
    dict(slug="strategy", title="Strategy and advisory",
         short="Clear, practical advice on the strategic and operational challenges facing healthcare organisations.",
         points=["Strategic planning and service development",
                 "Operational reviews and improvement",
                 "International healthcare partnerships between the UK and overseas organisations",
                 "Independent expert guidance for leadership teams"]),
    dict(slug="workforce", title="Workforce development and clinical education",
         short="Tailored education programmes that build the skills, confidence and leadership of your clinical teams.",
         points=["Bespoke training programmes for groups of clinicians",
                 "Clinical observerships with UK clinical partners",
                 "Medical English and communication training",
                 "Leadership development and postgraduate pathways"]),
    dict(slug="hospital-partnerships", title="Hospital partnerships",
         short="A partnership programme that gives hospitals access to UK expertise, medical conferences, devices and consultancy.",
         points=["Access to medical conferences and specialist events",
                 "Guidance on medical devices and new technology",
                 "Clinical exchanges and research collaboration",
                 "Ongoing expert advice from industry professionals"]),
    dict(slug="medical-conferences", title="Medical conferences and events",
         short="End-to-end planning and delivery of medical conferences, so your event runs smoothly and makes an impact.",
         points=["Event strategy, planning and logistics",
                 "Speaker identification and management",
                 "Delegate registration and engagement",
                 "International delegations to UK events"]),
    dict(slug="procurement", title="Medical technology and procurement",
         short="Access to quality medical supplies, equipment and technology at competitive prices, with expert support throughout.",
         points=["Sourcing medical supplies and equipment",
                 "Evaluating medical technology options",
                 "Supplier selection and negotiation",
                 "Support from specification to delivery"]),
    dict(slug="managed-services", title="Managed healthcare services",
         short="Flexible, ongoing support that gives your organisation the expertise and capacity it needs, when it needs it.",
         points=["Long-term programme management",
                 "Flexible access to specialist expertise",
                 "Coordinated delivery across London and Shanghai",
                 "Regular reporting and review"]),
]
ORG_SERVICES = [(s["slug"], s["title"], s["short"]) for s in CONSULTANCY]

SECTORS = [
    ("Hospitals and health systems", "Improving services, developing clinical teams and building international partnerships."),
    ("Universities and medical schools", "Widening access to education and connecting learners with UK clinical expertise."),
    ("Healthcare organisations", "Strategic and operational support for providers, institutions and professional bodies."),
    ("Medical technology companies", "Connecting innovation with the clinicians and organisations who use it."),
]

PROCESS = [
    ("Initial consultation", "A confidential conversation about your organisation, goals and timescales."),
    ("Discovery", "We take time to understand your context, challenges and the outcomes you need."),
    ("Proposal", "A tailored plan with clear scope, deliverables, costs and schedule."),
    ("Delivery", "A dedicated team in London and Shanghai manages delivery from start to finish."),
    ("Review", "We measure results with you and agree the next steps."),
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


def enquiry_form(p="", preselect="", enquirer="organisation", heading="Book a consultation"):
    opts = ['<option value="">Please choose…</option>', '<optgroup label="Consultancy">']
    for slug, label, _ in ORG_SERVICES:
        sel = " selected" if slug == preselect else ""
        opts.append(f'<option value="{slug}"{sel}>{e(label)}</option>')
    opts.append("</optgroup>")
    for key, label, _ in CATEGORIES:
        opts.append(f'<optgroup label="Education: {e(label)}">')
        for c in COURSES:
            if c["cat"] == key:
                sel = " selected" if c["slug"] == preselect else ""
                opts.append(f'<option value="{c["slug"]}"{sel}>{e(plain(c["title"]))}</option>')
        opts.append("</optgroup>")
    opts.append('<option value="other">Something else</option>')
    fid = "f-" + (preselect or "main")
    ind = " checked" if enquirer == "individual" else ""
    org = " checked" if enquirer == "organisation" else ""
    return f"""
<div class="form-box" id="enquire">
  <h2>{heading}</h2>
  <p class="meta">A member of our team will reply within [[two working days]]. Fields marked <span class="req">*</span> are required.</p>
  <form class="form enquiry" data-email="{CONFIG['email']}" data-endpoint="{CONFIG['form_endpoint']}" novalidate>
    <fieldset style="border:0;padding:0;margin:0">
      <legend style="font-weight:600;color:var(--navy-ink);font-size:.9rem;margin-bottom:8px;padding:0">I am</legend>
      <label class="check"><input type="radio" name="enquirer" value="organisation"{org}> Contacting on behalf of an organisation</label>
      <label class="check"><input type="radio" name="enquirer" value="individual"{ind}> A healthcare professional or student</label>
    </fieldset>
    <div class="row">
      <div><label for="{fid}-name">Full name <span class="req">*</span></label><input id="{fid}-name" name="name" autocomplete="name" required></div>
      <div><label for="{fid}-email">Email <span class="req">*</span></label><input id="{fid}-email" name="email" type="email" autocomplete="email" required></div>
    </div>
    <div class="row">
      <div><label for="{fid}-role">Organisation or profession</label><input id="{fid}-role" name="role" autocomplete="organization" placeholder="e.g. hospital name, or Cardiologist"></div>
      <div><label for="{fid}-country">Country</label><input id="{fid}-country" name="country" autocomplete="country-name"></div>
    </div>
    <div class="row">
      <div><label for="{fid}-phone">Phone or WhatsApp</label><input id="{fid}-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div><label for="{fid}-interest">I'm interested in <span class="req">*</span></label><select id="{fid}-interest" name="interest" required>{''.join(opts)}</select></div>
    </div>
    <div><label for="{fid}-msg">How can we help?</label><textarea id="{fid}-msg" name="message" placeholder="Tell us about your organisation or plans, your goals and any timescales."></textarea></div>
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
    links.append(f'<a class="btn btn-primary" href="{p}contact.html">Book a consultation</a>')
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="{p}index.html">
      <img class="logo-full" src="{p}assets/logo-colour.png" width="475" height="319" alt="London Medical Exchange">
      <img class="logo-short" src="{p}assets/lme-colour.png" width="332" height="196" alt="London Medical Exchange">
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">{''.join(links)}</nav>
  </div>
</header>"""


def footer(p):
    svc = "".join(f'<li><a href="{p}consultancy.html#{s["slug"]}">{e(s["title"])}</a></li>' for s in CONSULTANCY)
    edu = "".join(f'<li><a href="{p}education.html#{k}">{e(label)}</a></li>' for k, label, _ in CATEGORIES)
    c = CONFIG
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="footer-logo" href="{p}index.html"><img src="{p}assets/logo-white.png" width="653" height="439" alt="London Medical Exchange"></a>
        <p>Healthcare consultancy and medical education, connecting UK expertise with organisations and professionals worldwide.</p>
        {chat_buttons(p)}
      </div>
      <div><h2>Consultancy</h2><ul>{svc}</ul></div>
      <div><h2>Education</h2><ul>{edu}<li><a href="{p}observerships.html">Observerships</a></li></ul></div>
      <div>
        <h2>Contact</h2>
        <address>
          One Ariel Way, White City<br>London W12 7SL<br>United Kingdom<br><br>
          <a href="tel:{c['phone_link']}">{c['phone']}</a><br>
          <a href="mailto:{c['email']}">{c['email']}</a>
        </address>
        <ul style="margin-top:16px"><li><a href="{c['linkedin']}" rel="noopener">LinkedIn</a></li><li><a href="{c['youtube']}" rel="noopener">YouTube</a></li></ul>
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
<meta property="og:image" content="{CONFIG['site_url']}/assets/logo-colour.png">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#001a5c">
<link rel="icon" type="image/png" href="{p}assets/favicon.png">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="preload" href="{p}assets/fonts/plus-jakarta-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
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


def cta_band(p, title="Let's talk about your next project",
             text="Tell us about your organisation and goals. A senior member of our team will be in touch within [[two working days]].",
             enquirer="organisation", button="Book a consultation"):
    return f"""<section class="cta-band"><div class="wrap">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="actions"><a class="btn btn-accent" href="{p}contact.html?type={enquirer}">{button}</a>
  <a class="btn btn-outline-light" href="tel:{CONFIG['phone_link']}">Call {CONFIG['phone']}</a></div>
</div></section>"""


EDU_CTA = dict(title="Not sure which programme is right for you?",
               text="Tell us about your experience and goals, and we'll recommend the best route.",
               enquirer="individual", button="Send an enquiry")


def course_card(c, p=""):
    return f"""<a class="card card-link" href="{p}{course_url(c)}">
  <h3>{e(plain(c['title']))}</h3>
  <p class="meta">{tbc(e(c['fmt']))} · {tbc(e(c['length']))}</p>
  <p>{e(c['short'])}</p>
  <span class="more">Programme details</span>
</a>"""


# The brand's bar motif, drawn large for the home page.
HERO_ART = """<svg viewBox="0 0 440 470" role="img" aria-label="London Medical Exchange brand mark">
  <rect x="0"   y="190" width="56" height="140" rx="28" fill="#2f5fe0"/>
  <rect x="88"  y="10"  width="56" height="380" rx="28" fill="#f0b878"/>
  <rect x="176" y="170" width="56" height="290" rx="28" fill="#4f82f7"/>
  <rect x="264" y="110" width="56" height="230" rx="28" fill="#ffffff" fill-opacity=".92"/>
  <rect x="352" y="60"  width="56" height="130" rx="28" fill="#f0b878"/>
</svg>"""


def service_tiles(p=""):
    return "".join(
        f'<a class="service card-link" href="{p}consultancy.html#{s["slug"]}"><h3>{e(s["title"])}</h3>'
        f'<p>{e(s["short"])}</p><span class="link-arrow">Find out more</span></a>' for s in CONSULTANCY)


def sectors_list():
    return "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in SECTORS)


def process_steps():
    return "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in PROCESS)


def offices(dark=False):
    c = CONFIG
    return f"""<div class="offices">
  <div class="office"><h3>London</h3><address>One Ariel Way, White City<br>London W12 7SL, United Kingdom<br><a href="tel:{c['phone_link']}">{c['phone']}</a><br><a href="mailto:{c['email']}">{c['email']}</a></address></div>
  <div class="office"><h3>Shanghai</h3><address>3288, Building 5, No. 59 Xi North Road<br>Luxiang, Jinshan District, Shanghai, China<br><a href="mailto:{c['china_email']}">{c['china_email']}</a></address></div>
</div>"""


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
def build_home():
    edu_areas = "".join(f"<li>{e(label)}</li>" for _, label, _ in CATEGORIES)
    body = f"""
<section class="hero"><div class="wrap">
  <div>
    <p class="eyebrow">Healthcare consultancy · London and Shanghai</p>
    <h1>Expert healthcare consultancy, from London to the world</h1>
    <p class="lead">London Medical Exchange advises hospitals, universities and healthcare organisations on strategy, workforce development, partnerships and medical technology, and delivers education programmes that connect professionals with UK healthcare.</p>
    <div class="actions">
      <a class="btn btn-accent" href="contact.html?type=organisation">Book a consultation</a>
      <a class="btn btn-outline-light" href="consultancy.html">Our services</a>
    </div>
  </div>
  <div class="hero-art">{HERO_ART}</div>
</div></section>

<section class="block"><div class="wrap">
  <div class="section-head">
    <div><p class="eyebrow">What we do</p><h2>Consultancy across the healthcare system</h2></div>
    <p>From strategy to delivery, we bring UK healthcare expertise to organisations that want to improve care, develop their people and work internationally.</p>
  </div>
  <div class="grid grid-3">{service_tiles()}</div>
</div></section>

<section class="block dark"><div class="wrap">
  <div class="section-head">
    <div><p class="eyebrow">Who we work with</p><h2>Partners to organisations across healthcare</h2></div>
    <p>We tailor every engagement to the organisation we're working with and the outcomes it needs.</p>
  </div>
  <ul class="sectors">{sectors_list()}</ul>
</div></section>

<section class="block"><div class="wrap split">
  <div>
    <p class="eyebrow">Education and training</p>
    <h2>Developing healthcare professionals worldwide</h2>
    <p>Alongside our consultancy work, we run education programmes for individual clinicians and for groups from partner organisations, from clinical observerships in London to medical English and online postgraduate study.</p>
    <p style="margin-top:28px"><a class="btn btn-ghost" href="education.html">Explore education and training</a></p>
  </div>
  <div class="panel">
    <h3>Programme areas</h3>
    <ul class="ticks">{edu_areas}<li>Clinical observerships in London</li></ul>
  </div>
</div></section>

<section class="block alt"><div class="wrap">
  <div class="section-head">
    <div><p class="eyebrow">How we work</p><h2>A clear, collaborative process</h2></div>
    <p>Every engagement starts with listening. We agree the scope and outcomes with you before any work begins.</p>
  </div>
  <ol class="steps">{process_steps()}</ol>
</div></section>

<section class="block"><div class="wrap">
  <div class="section-head">
    <div><p class="eyebrow">Our offices</p><h2>London and Shanghai</h2></div>
    <p>Teams in two of the world's major healthcare markets, working together on every project.</p>
  </div>
  {offices()}
</div></section>

{cta_band('')}
"""
    page("index.html", "London Medical Exchange | Healthcare consultancy and medical education",
         "Healthcare consultancy from London and Shanghai: strategy, workforce development, hospital partnerships, medical conferences, procurement and medical technology, plus education programmes for healthcare professionals.",
         body)


def build_consultancy():
    rows = []
    for s in CONSULTANCY:
        pts = "".join(f"<li>{e(x)}</li>" for x in s["points"])
        rows.append(f"""<div class="split" id="{s['slug']}" style="padding:56px 0;border-top:1px solid var(--line);align-items:start;scroll-margin-top:100px">
  <div><h2 style="font-size:1.8rem">{e(s['title'])}</h2><p style="color:var(--muted);font-size:1.08rem">{e(s['short'])}</p>
  <a class="link-arrow" href="contact.html?type=organisation&amp;course={s['slug']}">Discuss your requirements</a></div>
  <ul class="ticks">{pts}</ul>
</div>""")
    body = f"""
<section class="page-head"><div class="wrap">
  <p class="eyebrow">Consultancy</p>
  <h1>Healthcare consultancy services</h1>
  <p class="lead">We work with hospitals, universities and healthcare organisations to plan, improve and deliver, bringing UK healthcare expertise to every engagement.</p>
</div></section>
<section class="block" style="padding-top:48px"><div class="wrap">{''.join(rows)}</div></section>
<section class="block dark"><div class="wrap">
  <div class="section-head">
    <div><p class="eyebrow">Who we work with</p><h2>Partners to organisations across healthcare</h2></div>
    <p>We tailor every engagement to the organisation we're working with and the outcomes it needs.</p>
  </div>
  <ul class="sectors">{sectors_list()}</ul>
</div></section>
<section class="block alt"><div class="wrap">
  <div class="section-head">
    <div><p class="eyebrow">How we work</p><h2>A clear, collaborative process</h2></div>
    <p>Every engagement starts with listening. We agree the scope and outcomes with you before any work begins.</p>
  </div>
  <ol class="steps">{process_steps()}</ol>
</div></section>
<section class="block"><div class="wrap" style="max-width:860px">
  {enquiry_form('', heading='Book a consultation')}
</div></section>
"""
    page("consultancy.html", "Healthcare consultancy services",
         "Strategy and advisory, workforce development, hospital partnerships, medical conferences, medical technology and procurement, and managed healthcare services from London Medical Exchange.",
         body, active="consultancy.html")


def build_education():
    groups = []
    for key, label, intro in CATEGORIES:
        cards = "".join(course_card(c) for c in COURSES if c["cat"] == key)
        extra = ('<p><a class="link-arrow" href="observerships.html">About our observership programmes</a></p>'
                 if key == "clinical" else "")
        groups.append(f"""<div class="course-group" id="{key}" style="scroll-margin-top:100px">
  <h2>{e(label)}</h2><p>{e(intro)}</p>{extra}
  <div class="grid grid-3">{cards}</div></div>""")
    body = f"""
<section class="page-head"><div class="wrap">
  <p class="eyebrow">Education and training</p>
  <h1>Education for healthcare professionals</h1>
  <p class="lead">Postgraduate study, clinical experience, medical English and professional development, for individual clinicians and for groups from partner organisations.</p>
</div></section>
<section class="block"><div class="wrap">
  <div class="panel" style="margin-bottom:72px">
    <h3>Training a team?</h3>
    <p style="margin:0 0 20px;max-width:62ch">We design tailored programmes for hospitals and organisations, combining courses, observerships and leadership development.</p>
    <a class="btn btn-accent" href="consultancy.html#workforce">Workforce development</a>
  </div>
  {''.join(groups)}
</div></section>
{cta_band('', **EDU_CTA)}
"""
    page("education.html", "Education and training",
         "Education and training for healthcare professionals: online postgraduate study, clinical observerships in London, medical English, OET and IELTS preparation, and professional development.",
         body, active="education.html")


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
    rel_html = f'<section class="block alt"><div class="wrap"><h2>Related programmes</h2><div class="grid grid-3">{rel}</div></div></section>' if related else ""
    body = f"""
<section class="page-head"><div class="wrap">
  <p class="crumbs"><a href="{p}education.html">Education and training</a> › <a href="{p}education.html#{c['cat']}">{e(cat_label)}</a></p>
  <h1>{e(c['title'])}</h1>
  <p class="lead">{e(c['short'])}</p>
</div></section>
<section class="block"><div class="wrap course-layout">
  <div>
    <div class="course-section"><h2>Who it's for</h2><p>{e(c['who'])}</p></div>
    <div class="course-section"><h2>About the programme</h2>{overview}</div>
    <div class="course-section"><h2>What you'll gain</h2><ul class="ticks">{outcomes}</ul></div>
    {included}
    <div class="course-section"><h2>Frequently asked questions</h2>{faqs}</div>
    {enquiry_form(p, preselect=c['slug'], enquirer='individual', heading='Apply or ask a question')}
  </div>
  <aside class="facts" aria-label="Programme summary">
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
         active="education.html")


def build_observerships():
    obs = next(c for c in COURSES if c["slug"] == "medical-observership")
    cards = "".join(course_card(c) for c in COURSES if c["cat"] == "clinical")
    inc = "".join(f"<li>{e(t)}</li>" for t in obs["included"])
    steps = [("Enquire", "Tell us your specialty, experience and preferred dates."),
             ("Match and apply", "We match you with a UK clinical partner and help with your documents and visa letter."),
             ("Arrive in London", "We meet you at the airport and take you to your accommodation."),
             ("Observe and present", "Finish with a 15-minute presentation and a certificate from the host hospital.")]
    st = "".join(f"<li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in steps)
    body = f"""
<section class="page-head"><div class="wrap">
  <p class="crumbs"><a href="education.html">Education and training</a></p>
  <h1>Clinical observerships</h1>
  <p class="lead">Experience UK healthcare from the inside. Observe UK doctors and nurses in your specialty, learn how the NHS manages patients, and build international connections.</p>
</div></section>
<section class="block"><div class="wrap">
  <h2>Choose your programme</h2>
  <div class="grid grid-3">{cards}</div>
</div></section>
<section class="block alt"><div class="wrap split" style="align-items:start">
  <div class="panel">
    <h3>We take care of the details</h3>
    <p>For London placements, our team arranges everything around your clinical time, so you can focus on learning.</p>
    <ul class="ticks">{inc}</ul>
  </div>
  <div>
    <h2>How it works</h2>
    <ol class="steps vertical">{st}</ol>
  </div>
</div></section>
{cta_band('', 'Ready to plan your observership?', 'Tell us your specialty and preferred dates and we will confirm availability.', 'individual', 'Send an enquiry')}
"""
    page("observerships.html", "Clinical observerships in London",
         "Medical observerships in London for international doctors and nurses, with accommodation, visa letter, airport transfer and 24/7 support included. Online observerships also available.",
         body, active="education.html")


def build_about():
    team = "".join(f"<li><strong>{e(n)}</strong><span>{e(r)}</span></li>" for n, r in TEAM)
    body = f"""
<section class="page-head"><div class="wrap">
  <p class="eyebrow">About us</p>
  <h1>Connecting UK healthcare expertise with the world</h1>
  <p class="lead">London Medical Exchange is a healthcare consultancy and education provider, working with organisations and professionals across the UK, China and beyond.</p>
</div></section>
<section class="block"><div class="wrap split" style="align-items:start">
  <div>
    <p class="eyebrow">Our purpose</p>
    <h2>Innovation for improved healthcare</h2>
    <p>We believe that by sharing knowledge, resources and best practice, we can work together to create a healthier world for all.</p>
  </div>
  <div>
    <p>For organisations, we provide consultancy across strategy, workforce development, hospital partnerships, medical conferences, procurement and medical technology, and managed healthcare services.</p>
    <p>For healthcare professionals, we offer clinical observerships in London, medical English and exam preparation, online postgraduate study and professional development.</p>
    <p>We are committed to excellence, integrity and innovation in everything we do.</p>
  </div>
</div></section>
<section class="block alt"><div class="wrap">
  <div class="section-head">
    <div><p class="eyebrow">Leadership</p><h2>Our team</h2></div>
    <p>A team in London and Shanghai with experience across clinical practice, education and international healthcare.</p>
  </div>
  <ul class="team">{team}</ul>
</div></section>
<section class="block"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Our offices</p><h2>London and Shanghai</h2></div><p></p></div>
  {offices()}
</div></section>
{cta_band('')}
"""
    page("about.html", "About us",
         "London Medical Exchange is a healthcare consultancy and education provider with offices in London and Shanghai, connecting UK healthcare expertise with organisations and professionals worldwide.",
         body, active="about.html")


def build_contact():
    body = f"""
<section class="page-head"><div class="wrap">
  <p class="eyebrow">Contact</p>
  <h1>Book a consultation</h1>
  <p class="lead">Tell us about your organisation and what you'd like to achieve. A member of our team will reply within [[two working days]].</p>
</div></section>
<section class="block"><div class="wrap course-layout">
  <div>{enquiry_form('', heading='Send an enquiry')}</div>
  <aside class="facts" aria-label="Contact details">
    <h2 style="font-size:1.2rem">Talk to us</h2>
    <p><strong>Phone</strong><br><a href="tel:{CONFIG['phone_link']}">{CONFIG['phone']}</a><br><span class="meta">[[Opening hours, e.g. Mon–Fri, 9am–5:30pm UK time]]</span></p>
    <p><strong>Email</strong><br><a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a></p>
    <p><strong>Messaging</strong></p>
    {chat_buttons('')}
    <hr style="border:0;border-top:1px solid var(--line);margin:28px 0">
    <div class="office" style="margin-bottom:22px"><h3>London</h3><address>One Ariel Way, White City<br>London W12 7SL<br>United Kingdom</address></div>
    <div class="office"><h3>Shanghai</h3><address>3288, Building 5, No. 59 Xi North Road<br>Luxiang, Jinshan District<br>Shanghai, China<br><a href="mailto:{CONFIG['china_email']}">{CONFIG['china_email']}</a></address></div>
  </aside>
</div></section>
"""
    page("contact.html", "Book a consultation",
         "Contact London Medical Exchange in London or Shanghai to book a consultation, or enquire about our education programmes, by form, phone, email, WhatsApp or WeChat.",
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
<section class="block"><div class="wrap"><p><a class="btn btn-primary" href="/index.html">Go to the home page</a> <a class="btn btn-ghost" href="/education.html">Education and training</a></p></div></section>"""
    page("404.html", "Page not found", "This page could not be found.", body)


def build_sitemap():
    pages = ["", "consultancy.html", "education.html", "observerships.html", "about.html",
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
    build_consultancy()
    build_education()
    build_observerships()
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
