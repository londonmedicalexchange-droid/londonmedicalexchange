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
    "site_url": "https://www.londonobserverships.co.uk",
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


ICON_PATHS = {
    "strategy": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    "workforce": '<circle cx="9" cy="8" r="3"/><path d="M3.5 19c0-3 2.5-5 5.5-5s5.5 2 5.5 5"/><circle cx="17" cy="9" r="2.4"/><path d="M16 14.2c2.6.2 4.5 2 4.5 4.8"/>',
    "hospital-partnerships": '<path d="M4 20V7l8-3 8 3v13"/><path d="M12 9v6M9 12h6"/><path d="M2.5 20h19"/>',
    "medical-conferences": '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    "procurement": '<path d="M3.5 7.5L12 3l8.5 4.5v9L12 21l-8.5-4.5z"/><path d="M3.5 7.5L12 12l8.5-4.5M12 12v9"/>',
    "managed-services": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    "file": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.6 2.6L16 9.5"/>',
    "chart": '<path d="M4 20V4M4 20h16"/><path d="M8 16v-4M12 16V8M16 16v-6"/>',
    "cap": '<path d="M2.5 9L12 4.5 21.5 9 12 13.5z"/><path d="M6.5 11v4.5c1.5 1.5 3.5 2.2 5.5 2.2s4-.7 5.5-2.2V11"/>',
    "stethoscope": '<path d="M6 3v6a4 4 0 008 0V3"/><path d="M10 13v2a5 5 0 0010 0v-1"/><circle cx="20" cy="12" r="2"/>',
    "book": '<path d="M4 5.5C6.5 4 9.5 4 12 5.5 14.5 4 17.5 4 20 5.5V19c-2.5-1.5-5.5-1.5-8 0-2.5-1.5-5.5-1.5-8 0z"/><path d="M12 5.5V19"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.7 5.6 3.7 9S14.5 18.4 12 21c-2.5-2.6-3.7-5.6-3.7-9S9.5 5.6 12 3z"/>',
    "building": '<path d="M4 20V6l8-3 8 3v14"/><path d="M9 20v-4h6v4M8.5 9h1M14.5 9h1M8.5 12.5h1M14.5 12.5h1"/>',
    "device": '<rect x="4" y="4" width="16" height="12" rx="2"/><path d="M9 20h6M12 16v4"/><path d="M8 10h2l1.5-2.5 2 5L15 10h1"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}


def icon(name, cls="icon"):
    return (f'<span class="{cls}" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICON_PATHS[name]}</svg></span>')


ARROW = ('<svg class="arr" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')
CIRCLE_ARROW = f'<span class="circle">{ARROW}</span>'

IDEAL_FOR = {
    "strategy": "Leadership teams",
    "workforce": "Clinical teams",
    "hospital-partnerships": "Hospitals",
    "medical-conferences": "Hospitals and societies",
    "procurement": "Procurement teams",
    "managed-services": "Long-term partners",
}
SECTOR_ICONS = ["building", "cap", "globe", "device"]
PROCESS_ICONS = ["chat", "search", "file", "check", "chart"]
CATEGORY_ICONS = {"postgraduate": "cap", "clinical": "stethoscope", "english": "book", "professional": "chart"}


def btn(href, text, cls="btn-primary"):
    return f'<a class="btn {cls}" href="{href}">{text} {ARROW}</a>'


def section_head(eyebrow, line1, line2, text="", button=""):
    side = f"<p>{text}</p>" if text else ""
    return f"""<div class="section-head">
  <div><p class="eyebrow">{eyebrow}</p><h2>{line1}<span class="accent">{line2}</span></h2></div>
  <div class="side">{side}{button}</div>
</div>"""


CHEVRON = ('<svg viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
           '<path d="M1 1.5l5 5 5-5"/></svg>')

TRAINING_SLUGS = ["medical-observership", "online-medical-observership", "leadership-in-healthcare",
                  "elderly-care-training", "medical-student-camp", "it-in-healthcare", "ai-in-healthcare"]
ENGLISH_SLUGS = ["english-for-doctors", "english-for-nurses", "english-for-gps", "english-for-radiography",
                 "english-for-pandemics", "medical-terminology", "medical-academic-writing",
                 "writing-for-publication", "ielts-preparation", "english-level-check"]


def _course(slug):
    return next(c for c in COURSES if c["slug"] == slug)


def mega(p, key, label, intro, links, current=False):
    items = "".join(f'<a href="{p}{href}"><strong>{e(t)}</strong><span>{e(d)}</span></a>' for t, href, d in links)
    cur = ' class="current"' if current else ""
    return f"""<div class="menu" data-menu="{key}">
  <button type="button" aria-expanded="false" aria-controls="mega-{key}"{cur}>{label} {CHEVRON}</button>
  <div class="mega" id="mega-{key}"><div class="inner">
    <div class="brand">
      <img src="{p}assets/logo-colour.png" width="475" height="319" alt="">
      <p class="tagline">Innovation · MedTech · Education · Conferences</p>
      <p>{intro}</p>
      <a class="btn btn-primary" href="{p}contact.html">Contact us {ARROW}</a>
    </div>
    <div class="links">{items}</div>
  </div></div>
</div>"""


def header(p, active):
    cur = lambda href: ' aria-current="page"' if href == active else ""
    training = [(plain(_course(s)["title"]), course_url(_course(s)), _course(s)["short"]) for s in TRAINING_SLUGS]
    training.append(("All observerships", "observerships.html", "Compare in-person and online clinical observerships."))
    english = [(plain(_course(s)["title"]), course_url(_course(s)), _course(s)["short"]) for s in ENGLISH_SLUGS]
    services = [(s["title"], f'consultancy.html#{s["slug"]}', s["short"]) for s in CONSULTANCY]
    edu_active = active in ("education.html",)
    nav = f"""
      <a href="{p}{course_url(_course('postgraduate-courses'))}"{cur(course_url(_course('postgraduate-courses')))}>Postgraduate Courses</a>
      {mega(p, 'training', 'Healthcare Training', 'Clinical observerships and professional development for doctors, nurses and healthcare teams.', training, edu_active)}
      <a href="{p}{course_url(_course('oet-preparation'))}">OET</a>
      {mega(p, 'english', 'Medical English', 'The English used in real clinical settings, and preparation for the exams you need to work abroad.', english)}
      {mega(p, 'services', 'Services', 'Consultancy for hospitals, universities and healthcare organisations, from strategy to delivery.', services, active == 'consultancy.html')}
      <a href="{p}about.html"{cur('about.html')}>Who We Are</a>
      <a class="btn" href="{p}contact.html">Contact Us</a>"""
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="{p}index.html" aria-label="London Medical Exchange home">
      <img class="full on-light" src="{p}assets/logo-colour.png" width="475" height="319" alt="London Medical Exchange">
      <img class="short on-light" src="{p}assets/lme-colour.png" width="332" height="196" alt="">
    </a>
    <div class="head-right">
      <div class="langbar" aria-label="Language">
        <span class="on" lang="en">English</span>
        <span lang="zh" aria-disabled="true" title="Coming soon">中文</span>
        <span lang="ja" aria-disabled="true" title="Coming soon">日本語</span>
        <span lang="ar" aria-disabled="true" title="Coming soon">العربية</span>
      </div>
      <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav class="nav" id="site-nav" aria-label="Main">{nav}
      </nav>
    </div>
  </div>
</header>"""


LINKEDIN_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 11-.01 5 2.5 2.5 0 01.01-5zM3 9.75h4V21H3zM9.5 9.75h3.8v1.6h.06c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5c0-1.2-.02-2.73-1.66-2.73-1.67 0-1.92 1.3-1.92 2.64V21h-4z"/></svg>'
YOUTUBE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 7.2a3 3 0 00-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 001 7.2 31 31 0 00.5 12a31 31 0 00.5 4.8 3 3 0 002.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 002.1-2.1 31 31 0 00.5-4.8 31 31 0 00-.5-4.8zM9.7 15.1V8.9l5.8 3.1z"/></svg>'


def footer(p):
    c = CONFIG
    edu = [("MSc, PGDip and PGCert", course_url(_course("postgraduate-courses"))),
           ("Medical Observership", course_url(_course("medical-observership"))),
           ("AI in Healthcare", course_url(_course("ai-in-healthcare"))),
           ("Leadership in Healthcare", course_url(_course("leadership-in-healthcare"))),
           ("Elderly Care Training", course_url(_course("elderly-care-training"))),
           ("Medical Student Camp", course_url(_course("medical-student-camp"))),
           ("Medical English", "education.html#english"),
           ("OET Preparation", course_url(_course("oet-preparation"))),
           ("IELTS Preparation", course_url(_course("ielts-preparation")))]
    edu_html = "".join(f'<li><a href="{p}{h}">{e(t)}</a></li>' for t, h in edu)
    return f"""<footer class="site-footer v2">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="footer-logo" href="{p}index.html"><img src="{p}assets/logo-white.png" width="653" height="439" alt="London Medical Exchange"></a>
        <p class="tag">Innovation · MedTech · Education · Conferences</p>
        <p class="office-name">London, UK</p>
        <address>One Ariel Way, White City<br>London W12 7SL, United Kingdom<br><a href="tel:{c['phone_link']}">{c['phone']}</a><br><a href="mailto:{c['email']}">{c['email']}</a></address>
        <p class="office-name">Shanghai, China</p>
        <address>3288, Building 5, No. 59 Xi North Road<br>Luxiang, Jinshan District, Shanghai<br><a href="mailto:{c['china_email']}">{c['china_email']}</a></address>
      </div>
      <div><h2>Education and training</h2><ul>{edu_html}</ul>
        <div class="social"><a href="{c['youtube']}" rel="noopener" aria-label="YouTube">{YOUTUBE_SVG}</a><a href="{c['linkedin']}" rel="noopener" aria-label="LinkedIn">{LINKEDIN_SVG}</a></div>
      </div>
      <div><h2>Services</h2>
        <a class="mini" href="{p}consultancy.html#hospital-partnerships"><img src="{p}assets/img/hospital-partnerships.jpg" alt="" loading="lazy"><div><strong>Hospital Partnerships</strong><span>Read more →</span></div></a>
        <a class="mini" href="{p}consultancy.html#medical-conferences"><img src="{p}assets/img/medical-conferences.jpg" alt="" loading="lazy"><div><strong>Medical Conferences</strong><span>Read more →</span></div></a>
        <a class="mini" href="{p}consultancy.html"><img src="{p}assets/img/gallery-01.jpg" alt="" loading="lazy"><div><strong>Consultancy</strong><span>Read more →</span></div></a>
      </div>
      <div><h2>Connect with us · WeChat and WhatsApp</h2>
        <div class="qrs">
          <figure><img src="{p}assets/img/qr-wechat.png" width="360" height="352" alt="WeChat QR code for London Medical Exchange" loading="lazy"><figcaption>WeChat</figcaption></figure>
          <figure><img src="{p}assets/img/qr-whatsapp.png" width="360" height="360" alt="WhatsApp QR code for London Medical Exchange" loading="lazy"><figcaption>WhatsApp</figcaption></figure>
        </div>
        <p style="margin-top:22px">London Medical Exchange brings together health professionals to deliver outstanding service, from education to medical consultancy.</p>
      </div>
    </div>
    <div class="footer-links">
      <a href="{p}consultancy.html">Services</a><a href="{p}education.html">Education and training</a><a href="{p}about.html">Who we are</a><a href="{p}contact.html">Contact us</a>
      <a href="{p}privacy.html">Privacy policy</a><a href="{p}cookies.html">Cookie policy</a><a href="{p}terms.html">Terms and conditions</a>
    </div>
    <div class="footer-legal">
      <p>© {c['year']} {c['legal_name']}. Registered in England and Wales, company number {c['company_number']}. Registered office: {c['registered_office']}. ICO registration: {c['ico_number']}.</p>
      <p><em>Innovation for improved healthcare</em></p>
    </div>
  </div>
</footer>"""


def page(path, title, description, body, active="", canonical=None):
    depth = path.count("/")
    p = "../" * depth
    url = f"{CONFIG['site_url']}/{canonical if canonical is not None else path}"
    full_title = title if title.startswith("London Medical Exchange") else f"{title} | London Medical Exchange"
    # Optional banner photo: save one as assets/hero.jpg and it is used automatically.
    hero_style = ""
    if (ROOT / "assets" / "hero.jpg").exists():
        hero_style = f'<style>.hero{{--hero-img:url("{p}assets/hero.jpg")}}</style>'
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
<meta name="theme-color" content="#00133f">
<link rel="icon" type="image/png" href="{p}assets/favicon.png">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="preload" href="{p}assets/fonts/plus-jakarta-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/site.css">
{hero_style}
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


def cta_band(p, title="Let's talk about <span class=\"accent\">your next project.</span>",
             text="Tell us about your organisation and goals. A senior member of our team will be in touch within [[two working days]].",
             enquirer="organisation", button="Book a consultation"):
    return f"""<section class="cta-band"><div class="wrap">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="actions">{btn(f'{p}contact.html?type={enquirer}', button, 'btn-accent')}
  <a class="btn btn-glass" href="tel:{CONFIG['phone_link']}">Call {CONFIG['phone']}</a></div>
</div></section>"""


EDU_CTA = dict(title='Not sure which programme <span class="accent">is right for you?</span>',
               text="Tell us about your experience and goals, and we'll recommend the best route.",
               enquirer="individual", button="Send an enquiry")


def page_head(eyebrow, line1, line2, lead, crumbs=""):
    return f"""<section class="page-head"><div class="wrap">
  {crumbs}<p class="eyebrow">{eyebrow}</p>
  <h1>{line1}<span class="accent">{line2}</span></h1>
  <p class="lead">{lead}</p>
</div></section>"""


def course_card(c, p="", number=None):
    cat_label = next(l for k, l, _ in CATEGORIES if k == c["cat"])
    num = f'<span class="num">{number:02d}</span>' if number else ""
    return f"""<a class="card" href="{p}{course_url(c)}">
  <div class="top">{icon(CATEGORY_ICONS[c['cat']])}{num}</div>
  <p class="label">{e(cat_label)}</p>
  <h3>{e(plain(c['title']))}</h3>
  <p class="meta">{tbc(e(c['fmt']))} · {tbc(e(c['length']))}</p>
  <p>{e(c['short'])}</p>
  <span class="go">View programme {CIRCLE_ARROW}</span>
</a>"""


# The brand's bar motif, drawn large as a background decoration.
HERO_ART = """<svg viewBox="0 0 440 470" aria-hidden="true">
  <rect x="0"   y="190" width="56" height="140" rx="28" fill="#4f82f7"/>
  <rect x="88"  y="10"  width="56" height="380" rx="28" fill="#f0b878"/>
  <rect x="176" y="170" width="56" height="290" rx="28" fill="#4f82f7"/>
  <rect x="264" y="110" width="56" height="230" rx="28" fill="#ffffff"/>
  <rect x="352" y="60"  width="56" height="130" rx="28" fill="#f0b878"/>
</svg>"""


def service_cards(p=""):
    out = []
    for i, s in enumerate(CONSULTANCY, 1):
        out.append(f"""<a class="card" href="{p}consultancy.html#{s['slug']}">
  <div class="top">{icon(s['slug'])}<span class="num">{i:02d}</span></div>
  <h3>{e(s['title'])}</h3>
  <p>{e(s['short'])}</p>
  <div class="foot"><span class="pill-tag">Ideal for</span>{e(IDEAL_FOR[s['slug']])}</div>
</a>""")
    return "".join(out)


def sector_cards():
    return "".join(f'<div class="sector">{icon(SECTOR_ICONS[i])}<h3>{e(t)}</h3><p>{e(d)}</p></div>'
                   for i, (t, d) in enumerate(SECTORS))


def stepper(steps, icons=None):
    items = []
    for i, (t, d) in enumerate(steps):
        ic = icon(icons[i], "icon peach" if i == len(steps) - 1 else "icon") if icons else ""
        items.append(f"""<div class="step"><span class="dot">{i + 1}</span>
  <div class="card">{ic}<p class="label">Step {i + 1:02d}</p><h3>{e(t)}</h3><p>{e(d)}</p></div></div>""")
    return f'<div class="stepper" style="--n:{len(steps)}">{"".join(items)}</div>'


def offices():
    c = CONFIG
    return f"""<div class="offices">
  <div class="office">{icon('building')}<h3 style="margin-top:18px">London</h3><address>One Ariel Way, White City<br>London W12 7SL, United Kingdom<br><a href="tel:{c['phone_link']}">{c['phone']}</a><br><a href="mailto:{c['email']}">{c['email']}</a></address></div>
  <div class="office">{icon('globe')}<h3 style="margin-top:18px">Shanghai</h3><address>3288, Building 5, No. 59 Xi North Road<br>Luxiang, Jinshan District, Shanghai, China<br><a href="mailto:{c['china_email']}">{c['china_email']}</a></address></div>
</div>"""


def finder():
    opts = ['<option value="">Choose a service or programme…</option>', '<optgroup label="Consultancy">']
    opts += [f'<option value="consultancy.html#{s["slug"]}">{e(s["title"])}</option>' for s in CONSULTANCY]
    opts.append("</optgroup>")
    for key, label, _ in CATEGORIES:
        opts.append(f'<optgroup label="{e(label)}">')
        opts += [f'<option value="{course_url(c)}">{e(plain(c["title"]))}</option>' for c in COURSES if c["cat"] == key]
        opts.append("</optgroup>")
    chips = [("Strategy and advisory", "consultancy.html#strategy"),
             ("Hospital partnerships", "consultancy.html#hospital-partnerships"),
             ("Observerships", "observerships.html"),
             ("Medical English", "education.html#english")]
    chip_html = "".join(f'<a href="{h}">{e(t)}</a>' for t, h in chips)
    return f"""<form class="finder" role="search" aria-label="Find a service or programme">
  {icon('search', 'ico')}
  <div class="field"><label for="finder-select">How can we help?</label>
  <select id="finder-select">{''.join(opts)}</select></div>
  <button class="btn btn-primary" type="submit">Explore {ARROW}</button>
</form>
<div class="chips"><span>Popular:</span>{chip_html}</div>"""


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
GALLERY = [
    ("gallery-01.jpg", "UK–Shanghai Healthcare Innovation Symposium", "wide"),
    ("gallery-02.jpg", "Panel discussion on stage at an international healthcare conference", "tall"),
    ("gallery-03.jpg", "Signing ceremony between Queen Mary University of London and London Medical Exchange", ""),
    ("gallery-04.jpg", "Medical students receiving certificates at a study camp", ""),
    ("gallery-05.jpg", "Delegates at a UK–China healthcare workforce conference", "wide"),
    ("gallery-06.jpg", "Speaking at a healthcare cooperation event", "tall"),
    ("gallery-07.jpg", "Hospital visit with clinical partners", ""),
    ("gallery-08.jpg", "Signing an agreement at a workforce development conference", ""),
    ("gallery-09.jpg", "Unveiling ceremony of a China–UK medical exchange cooperation base", "wide"),
    ("gallery-10.jpg", "Delegation visit to a partner hospital", "tall"),
    ("gallery-11.jpg", "Group photo with international delegates", ""),
    ("gallery-12.jpg", "UK–China healthcare workforce development conference", ""),
]


def build_home():
    def tile(slug, title, text, ic):
        c = _course(slug)
        return f"""<div class="tile">{icon(ic)}<h3>{e(title)}</h3><p>{e(text)}</p>
  <a class="btn btn-ghost" href="{course_url(c)}">Read more {ARROW}</a></div>"""
    # Alternate one large photo with a column of two smaller ones.
    cols, i = [], 0
    while i < len(GALLERY):
        if len(cols) % 2 == 0:
            group, i = GALLERY[i:i + 1], i + 1
            cls = "gcol big"
        else:
            group, i = GALLERY[i:i + 2], i + 2
            cls = "gcol"
        figs = "".join(f'<figure><img src="assets/img/{f}" alt="{e(alt)}" loading="lazy"></figure>' for f, alt, _ in group)
        cols.append(f'<div class="{cls}">{figs}</div>')
    gal = "".join(cols)
    body = f"""
<section class="photo-hero">
  <div class="wrap">
    <p class="strap">Innovation<b>|</b>MedTech<b>|</b>Education<b>|</b>Conferences</p>
    <h1>Innovation for <span class="accent">improved healthcare</span></h1>
    <p class="lead">By sharing knowledge, resources and best practice, we can work together to create a healthier world for all.</p>
    <div class="actions">
      {btn('contact.html?type=organisation', 'Grow your organisation with LME', 'btn-accent')}
      <a class="btn btn-glass" href="education.html">Explore our programmes</a>
    </div>
  </div>
  <div class="hero-stats" aria-hidden="true"><span>London</span><span>Shanghai</span></div>
</section>

<section class="block tint"><div class="wrap intro">
  <div class="mark"><img src="assets/lme-colour.png" width="332" height="196" alt=""></div>
  <div>
    <p class="eyebrow rule">Consultancy</p>
    <h2>Managed healthcare <span class="accent">services</span></h2>
    <p>Our managed services help hospitals, institutions and organisations achieve lasting value through flexibility, expertise and strategic support. We provide comprehensive consultancy and tailored solutions, giving you access to the knowledge and resources needed to improve healthcare outcomes.</p>
    <div class="pills">{''.join(f'<span>{e(s["title"])}</span>' for s in CONSULTANCY)}</div>
    {btn('consultancy.html', 'Start today')}
  </div>
</div></section>

<section class="block white" style="padding-bottom:88px"><div class="wrap">
  {section_head('Partnerships and events', 'Working together ', 'across the UK and China.', 'Symposiums, signing ceremonies, hospital visits and study camps with our partners.', '<div class="gallery-nav"><button type="button" data-dir="-1" aria-label="Previous photos">&#8592;</button><button type="button" data-dir="1" aria-label="Next photos">&#8594;</button></div>')}
</div>
<div class="gallery-wrap"><div class="gallery" tabindex="0" aria-label="Photos of partnerships and events">{gal}</div></div>
</section>

<section class="block tint"><div class="wrap">
  {section_head('Education and training', 'Programmes for ', 'healthcare professionals.', 'Medical English, elderly care, clinical observerships and leadership, taught by experienced clinicians and academics.', btn('education.html', f'All {len(COURSES)} programmes'))}
  <div class="checker">
    <div class="img" style="background-image:url('assets/img/medical-english.jpg')" role="img" aria-label="Nurse writing clinical notes"></div>
    <div class="pair">
      {tile('english-for-doctors', 'Medical English training courses', 'Communicating accurately and effectively is critical to patients’ safety, care and wellbeing. Our online courses teach the English used in healthcare.', 'book')}
      {tile('elderly-care-training', 'Elderly care training for healthcare professionals', 'Equips doctors, nurses and care workers with the skills and knowledge to care for older people safely and effectively.', 'workforce')}
    </div>
    <div class="pair row-b">
      {tile('medical-observership', 'Medical Observership Programme', 'A clinical placement where doctors and nurses observe and learn alongside UK clinicians in their own specialty.', 'stethoscope')}
      {tile('leadership-in-healthcare', 'Leadership for healthcare professionals', 'A practical, real-world course for healthcare leaders, with online lectures from UCL academics.', 'chart')}
    </div>
    <div class="img row-b" style="background-image:url('assets/img/clinical-training.jpg')" role="img" aria-label="Clinicians training with virtual reality headsets"></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="media"><img src="assets/img/hospital-partnerships.jpg" alt="Aerial view of a modern hospital campus" loading="lazy"></div>
  <div>
    <p class="eyebrow rule">Services</p>
    <h2>Hospital <span class="accent">partnerships</span></h2>
    <p>Our partnership programme gives hospitals exclusive access to medical conferences, medical devices and consultancy, so your teams stay up to date with the latest advances and can draw on expert guidance from industry professionals.</p>
    <ul class="ticks">{''.join(f'<li>{e(x)}</li>' for x in CONSULTANCY[2]['points'])}</ul>
    {btn('consultancy.html#hospital-partnerships', 'Read more')}
  </div>
</div></section>

<section class="band flip"><div class="wrap">
  <div class="media"><img src="assets/img/medical-conferences.jpg" alt="Audience at a medical conference" loading="lazy"></div>
  <div>
    <p class="eyebrow rule">Services</p>
    <h2>Medical <span class="accent">conferences</span></h2>
    <p>We specialise in helping you plan and run successful medical conferences. Our experienced team provides full support and expert guidance, from logistics and speaker management to attendee engagement, so your event runs smoothly and makes an impact.</p>
    <ul class="ticks">{''.join(f'<li>{e(x)}</li>' for x in CONSULTANCY[3]['points'])}</ul>
    {btn('consultancy.html#medical-conferences', 'Read more')}
  </div>
</div></section>

{cta_band('')}
"""
    page("index.html", "London Medical Exchange | Healthcare consultancy, education and conferences",
         "London Medical Exchange brings together health professionals to deliver outstanding service, from medical education and clinical observerships to healthcare consultancy, hospital partnerships and medical conferences.",
         body)


def build_consultancy():
    rows = []
    for i, s in enumerate(CONSULTANCY, 1):
        pts = "".join(f"<li>{e(x)}</li>" for x in s["points"])
        rows.append(f"""<div class="service-row" id="{s['slug']}">
  <div>
    <div class="top">{icon(s['slug'])}<span class="num">{i:02d}</span></div>
    <h2>{e(s['title'])}</h2>
    <p style="margin-top:14px">{e(s['short'])}</p>
    <p class="small-note"><span class="pill-tag">Ideal for</span> &nbsp;{e(IDEAL_FOR[s['slug']])}</p>
    <p style="margin-top:22px">{btn(f"contact.html?type=organisation&amp;course={s['slug']}", 'Discuss your requirements', 'btn-ghost')}</p>
  </div>
  <div><p class="eyebrow">What we do</p><ul class="ticks">{pts}</ul></div>
</div>""")
    body = f"""
{page_head('Consultancy', 'Healthcare consultancy ', 'services.',
           'We work with hospitals, universities and healthcare organisations to plan, improve and deliver, bringing UK healthcare expertise to every engagement.')}
<section class="block tint"><div class="wrap">{''.join(rows)}</div></section>
<section class="block dark"><div class="wrap">
  {section_head('Who we work with', 'Partners to organisations ', 'across healthcare.',
                "We tailor every engagement to the organisation we're working with and the outcomes it needs.")}
  <div class="grid grid-4">{sector_cards()}</div>
</div></section>
<section class="block"><div class="wrap">
  {section_head('How we work', 'A clear, ', 'collaborative process.',
                'Every engagement starts with listening. We agree the scope and outcomes with you before any work begins.')}
  {stepper(PROCESS, PROCESS_ICONS)}
</div></section>
<section class="block tint" style="padding-top:0"><div class="wrap" style="max-width:880px">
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
        extra = (btn('observerships.html', 'About our observerships', 'btn-ghost') if key == "clinical" else "")
        first, _, rest = label.partition(" ")
        groups.append(f"""<div class="course-group" id="{key}">
  {section_head(e(label), e(first) + ' ', e(rest or ''), e(intro), extra)}
  <div class="grid grid-3">{cards}</div></div>""")
    body = f"""
{page_head('Education and training', 'Education for ', 'healthcare professionals.',
           'Postgraduate study, clinical experience, medical English and professional development, for individual clinicians and for groups from partner organisations.')}
<section class="block tint"><div class="wrap">
  <div class="feature" style="margin:0 0 88px">{icon('workforce')}<div><h3>Training a team?</h3>
    <p>We design tailored programmes for hospitals and organisations, combining courses, observerships and leadership development.</p>
    {btn('consultancy.html#workforce', 'Workforce development')}</div></div>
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
    rel_html = (f'<section class="block white"><div class="wrap">'
                f'{section_head("Related programmes", "You may also ", "be interested in.")}'
                f'<div class="grid grid-3">{rel}</div></div></section>') if related else ""
    crumbs = (f'<p class="crumbs"><a href="{p}education.html">Education and training</a> › '
              f'<a href="{p}education.html#{c["cat"]}">{e(cat_label)}</a></p>')
    body = f"""
<section class="page-head"><div class="wrap">
  {crumbs}<p class="eyebrow">{e(cat_label)}</p>
  <h1>{e(c['title'])}</h1>
  <p class="lead">{e(c['short'])}</p>
</div></section>
<section class="block tint"><div class="wrap course-layout">
  <div>
    <div class="content-card">
      <div class="course-section"><h2>Who it's for</h2><p>{e(c['who'])}</p></div>
      <div class="course-section"><h2>About the programme</h2>{overview}</div>
      <div class="course-section"><h2>What you'll gain</h2><ul class="ticks">{outcomes}</ul></div>
      {included}
      <div class="course-section"><h2>Frequently asked questions</h2>{faqs}</div>
    </div>
    {enquiry_form(p, preselect=c['slug'], enquirer='individual', heading='Apply or ask a question')}
  </div>
  <aside class="facts" aria-label="Programme summary">
    <p class="eyebrow">At a glance</p>
    <dl>
      <dt>Format</dt><dd>{e(c['fmt'])}</dd>
      <dt>Length</dt><dd>{e(c['length'])}</dd>
      <dt>Price</dt><dd>{e(c['price'])}</dd>
      <dt>Starts</dt><dd>{e(c['start'])}</dd>
    </dl>
    <a class="btn btn-primary" href="#enquire">Apply or enquire {ARROW}</a>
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
    body = f"""
{page_head('Clinical observerships', 'Experience UK healthcare ', 'from the inside.',
           'Observe UK doctors and nurses in your specialty, learn how the NHS manages patients, and build international connections.',
           '<p class="crumbs"><a href="education.html">Education and training</a></p>')}
<section class="block tint"><div class="wrap">
  {section_head('Programmes', 'Choose your ', 'observership.')}
  <div class="grid grid-3">{cards}</div>
</div></section>
<section class="block"><div class="wrap">
  {section_head('How it works', 'From enquiry ', 'to certificate.', 'Our London team supports you at every stage.', btn('contact.html?type=individual&course=medical-observership', 'Plan your observership'))}
  {stepper(steps, ['chat', 'file', 'globe', 'check'])}
</div></section>
<section class="block white"><div class="wrap split">
  <div>
    <p class="eyebrow">Included in London placements</p>
    <h2>We take care of <span class="accent">the details.</span></h2>
    <p>Our team arranges everything around your clinical time, so you can focus on learning.</p>
  </div>
  <div class="panel"><ul class="ticks cols-2">{inc}</ul></div>
</div></section>
{cta_band('', 'Ready to plan <span class="accent">your observership?</span>', 'Tell us your specialty and preferred dates and we will confirm availability.', 'individual', 'Send an enquiry')}
"""
    page("observerships.html", "Clinical observerships in London",
         "Medical observerships in London for international doctors and nurses, with accommodation, visa letter, airport transfer and 24/7 support included. Online observerships also available.",
         body, active="education.html")


def build_about():
    def initials(n):
        parts = [x for x in n.replace("Dr ", "").split() if x]
        return (parts[0][0] + parts[-1][0]).upper()
    team = "".join(f'<li><span class="avatar">{initials(n)}</span><strong>{e(n)}</strong><span>{e(r)}</span></li>' for n, r in TEAM)
    body = f"""
{page_head('About us', 'Connecting UK healthcare ', 'expertise with the world.',
           'London Medical Exchange is a healthcare consultancy and education provider, working with organisations and professionals across the UK, China and beyond.')}
<section class="block tint"><div class="wrap split" style="align-items:start">
  <div>
    <p class="eyebrow">Our purpose</p>
    <h2>Innovation for <span class="accent">improved healthcare.</span></h2>
    <p>We believe that by sharing knowledge, resources and best practice, we can work together to create a healthier world for all.</p>
  </div>
  <div class="content-card">
    <p>For organisations, we provide consultancy across strategy, workforce development, hospital partnerships, medical conferences, procurement and medical technology, and managed healthcare services.</p>
    <p>For healthcare professionals, we offer clinical observerships in London, medical English and exam preparation, online postgraduate study and professional development.</p>
    <p style="margin:0">We are committed to excellence, integrity and innovation in everything we do.</p>
  </div>
</div></section>
<section class="block"><div class="wrap">
  {section_head('Leadership', 'Our ', 'team.', 'A team in London and Shanghai with experience across clinical practice, education and international healthcare.')}
  <ul class="team">{team}</ul>
</div></section>
<section class="block tint"><div class="wrap">
  {section_head('Our offices', 'London ', 'and Shanghai.')}
  {offices()}
</div></section>
{cta_band('')}
"""
    page("about.html", "About us",
         "London Medical Exchange is a healthcare consultancy and education provider with offices in London and Shanghai, connecting UK healthcare expertise with organisations and professionals worldwide.",
         body, active="about.html")


def build_contact():
    body = f"""
{page_head('Contact', 'Book a ', 'consultation.',
           "Tell us about your organisation and what you'd like to achieve. A member of our team will reply within [[two working days]].")}
<section class="block tint"><div class="wrap course-layout">
  <div style="margin-top:-24px">{enquiry_form('', heading='Send an enquiry')}</div>
  <aside class="facts" aria-label="Contact details">
    <h2>Talk to us</h2>
    <p><strong>Phone</strong><br><a href="tel:{CONFIG['phone_link']}">{CONFIG['phone']}</a><br><span class="meta">[[Opening hours, e.g. Mon–Fri, 9am–5:30pm UK time]]</span></p>
    <p><strong>Email</strong><br><a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a></p>
    <p><strong>Messaging</strong></p>
    {chat_buttons('')}
    <hr style="border:0;border-top:1px solid var(--line);margin:28px 0">
    <p class="eyebrow">London</p><address style="font-style:normal;color:var(--muted);margin-bottom:22px">One Ariel Way, White City<br>London W12 7SL<br>United Kingdom</address>
    <p class="eyebrow">Shanghai</p><address style="font-style:normal;color:var(--muted)">3288, Building 5, No. 59 Xi North Road<br>Luxiang, Jinshan District<br>Shanghai, China<br><a href="mailto:{CONFIG['china_email']}">{CONFIG['china_email']}</a></address>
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
        "\n"
        "# Send londonobserverships.co.uk and plain http to https://www.londonobserverships.co.uk\n"
        "# (only for this domain, so the Cloudways test address still works).\n"
        "RewriteEngine On\n"
        "RewriteCond %{REQUEST_URI} !^/\\.well-known/\n"
        "RewriteCond %{HTTP_HOST} ^(www\\.)?londonobserverships\\.co\\.uk$ [NC]\n"
        "RewriteCond %{HTTP_HOST} !^www\\. [NC,OR]\n"
        "RewriteCond %{HTTP:X-Forwarded-Proto} !https\n"
        "RewriteRule ^ https://www.londonobserverships.co.uk%{REQUEST_URI} [L,R=301]\n"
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
