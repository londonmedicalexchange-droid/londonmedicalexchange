#!/usr/bin/env python3
"""Build the London Medical Exchange website into ./site.

Run:  python3 build.py

All pages share one header, footer and enquiry form, so a change made here
appears everywhere. Text written as [[like this]] is a placeholder still to be
confirmed: it is shown highlighted in yellow on the page so nothing is missed.
Search this file for "[[" to find every one.
"""
import hashlib
import html
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "site"


def asset_version(name):
    """Short fingerprint of an asset's contents, added to its URL (site.css?v=…) so browsers
    fetch the new file after every change instead of a cached copy (the host caches CSS/JS for a year)."""
    data = (ROOT / "assets" / name).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha1(data).hexdigest()[:10]


CSS_V = asset_version("site.css")
JS_V = asset_version("site.js")

# ---------------------------------------------------------------------------
# Company details: fill these in once and they update every page.
# ---------------------------------------------------------------------------
CONFIG = {
    "site_url": "https://www.londonobserverships.co.uk",
    "legal_name": " London Medical Exchange Ltd",
    "company_number": "11950922",
    "registered_office": "Mayes House, Vansittart Estate, Arthur Road, Windsor, England, SL4 1SE",
    "ico_number": "ZB022550",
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
# who it's for, length, format, start dates, outcomes, FAQs, apply.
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

TBC_DATES = "[[Start dates]]"

COURSES = [
    # --- Postgraduate -----------------------------------------------------
    dict(
        slug="postgraduate-courses", cat="postgraduate",
        title="Online postgraduate courses (MSc, PGDip, PGCert)",
        short="Online MSc, PGDip and PGCert programmes delivered with Queen Mary University of London.",
        who="Doctors, nurses and allied health professionals with a first degree who want a UK postgraduate qualification without relocating.",
        fmt="Online, part-time", length="9 months to 3 years, depending on the programme",
        start="Enrolment in September and January",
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
            ("What are the entry requirements?", "Requirements vary by programme. For example, QMUL's Global Public Health (online) MSc asks for a 2:1 or above in a relevant subject, or the international equivalent, and IELTS Academic 6.5 overall with at least 6.0 in each part. We will check the requirements for your chosen programme with you."),
            ("How is online teaching delivered?", "Through QMUL's virtual learning platform, QM+, with pre-recorded lectures, interactive forums, practice exercises and peer discussions. Each module has a tutor, and live webinars are optional and recorded."),
            ("How do I apply?", "Contact us. Our team helps you choose a programme, prepare your application and enrol."),
        ],
    ),
    # --- Clinical experience ---------------------------------------------
    dict(
        slug="medical-observership", cat="clinical",
        title="Medical Observership Programme",
        short="A clinical placement in London where you observe and learn alongside UK doctors and nurses in your specialty.",
        who="Qualified doctors and nurses from outside the UK who want first-hand experience of UK clinical practice.",
        fmt="In person, United Kingdom", length="4 to 24 weeks",
        start="Available throughout this year",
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
            ("What documents will I need?", "<ul><li>Proof of qualification</li><li>CV</li><li>Professional references</li><li>Vaccination record</li><li>Proof of English level</li></ul>"),
            ("Do you help with visas?", "Yes. We provide a visa support letter. The visa decision itself is made by UK Visas and Immigration."),
        ],
    ),
    dict(
        slug="medical-student-camp", cat="clinical",
        title="Medical Student Camp",
        short="A summer or winter study camp in London or Liverpool where medical students learn alongside NHS clinicians and experience UK clinical training.",
        who="International medical students in their pre-clinical or clinical years.",
        fmt="In person, London and Liverpool", length="2 weeks",
        start="Summer and winter",
        overview=[
            "The UK's National Health Service (NHS) is known worldwide for care that is free at the point of need, for its medical research and for its links with some of the world's leading medical schools.",
            "Our summer and winter study camps give medical students real clinical experience in a UK hospital setting. You learn directly from experienced NHS clinicians and educators, observe real doctor–patient consultations, and see how multidisciplinary teams work, how patient care is managed and how complex clinical decisions are made.",
            "The experience builds your medical knowledge, practical skills and international outlook, and gives you valuable connections with UK doctors and fellow medical students from around the world, adding strength to your future medical applications and career.",
        ],
        outcomes=[
            "Clinical observation alongside NHS doctors and healthcare professionals",
            "Hands-on clinical skills and simulation training",
            "Insight into the NHS and UK medical training pathways",
            "Connections with UK doctors and international medical students",
            "A certificate on completion",
        ],
        included=[
            "Private room with its own bathroom",
            "Accommodation managed for you, with Wi-Fi, bills and cleaning included",
            "Help with hospital HR documents",
            "Visa invitation letter",
            "Airport transfers in the UK",
            "24/7 emergency contact",
        ],
        faqs=[
            ("Who can apply?", "International medical students in their pre-clinical or clinical years."),
            ("Will I treat patients?", "No. Students observe clinical practice and take part in teaching and simulation; they do not treat patients."),
            ("Where will I stay?", "Each student has a private room with their own bathroom, a shared kitchen and laundry facilities, with all bills, Wi-Fi and 24-hour security included. Accommodation is within about 90 minutes of the main study sites by public transport."),
            ("What certificate will I receive?", "Every student receives a certificate on completion. On the Liverpool camp, the certificate of participation is issued by the University of Liverpool."),
            ("Do you help with visas?", "Yes. We provide a visa invitation letter. The visa decision itself is made by UK Visas and Immigration."),
        ],
    ),
    # --- Medical English --------------------------------------------------
    dict(
        slug="oet-preparation", cat="english",
        title="OET preparation",
        short="Prepare for the Occupational English Test, the English exam designed for healthcare professionals.",
        who="Doctors and nurses who need an OET result to register or work in an English-speaking country.",
        fmt="Online", length="20 weeks", start="Contact us to discuss",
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
        fmt="Online", length="50 hours", start="Contact us to discuss",
        overview=["Our online IELTS course teaches the language, techniques and strategies you need to maximise your score, with two complete, timed practice tests."],
        outcomes=["The language, techniques and strategies you need to maximise your score",
                  "Two complete IELTS practice tests, timed so you see how you will perform",
                  "Video tutorials and interactive questions with instant feedback and explanations",
                  "Progress and scores you can easily track"],
        faqs=[],
    ),
    dict(
        slug="english-for-doctors", cat="english",
        title="English for doctors",
        short="The English doctors need for consultations, history taking, handovers and clinical writing.",
        who="Doctors whose first language is not English.",
        fmt="Online", length="100 hours", start="Contact us to discuss",
        overview=["Communicating accurately and effectively is critical to patients' safety, care and wellbeing. This course teaches the English doctors use every day, from taking a history and explaining a diagnosis to handing over to colleagues and writing clinical notes."],
        outcomes=["Confident history taking and patient explanations", "Clear handovers and case presentations", "Accurate clinical notes and letters", "[[Further outcomes]]"],
        faqs=[("What level of English do I need to start?", "[[e.g. CEFR B1 or above. You can check your level with our free English level check.]]")],
    ),
    dict(
        slug="english-for-nurses", cat="english",
        title="English for nurses",
        short="Practical English for patient care, handovers, care plans and working in a nursing team.",
        who="Nurses whose first language is not English.",
        fmt="Online", length="100 hours", start="Contact us to discuss",
        overview=["This course teaches the English nurses use on the ward: talking with patients and families, handing over, writing care plans and working with the wider team."],
        outcomes=["Clear communication with patients and families", "Accurate handovers and nursing notes",
                  "Safe drug calculations and medication checks", "Confident use of hospital charts and SBAR"],
        faqs=[("What level of English do I need to start?",
               "The course is designed for nurses with an intermediate (B1–B2) level of English. Not sure of your level? Take our free <a href=\"english-level-check.html\">English level check</a>."),
              ("Can nursing students join?",
               "Yes. The course is for nursing professionals and students who work or study in English."),
              ("Do you offer one-to-one tutoring?",
               "Yes. We offer private one-to-one online tutoring with our experienced tutors. <a href=\"../contact.html\">Contact us</a> for more details.")],
    ),
    dict(
        slug="english-for-gps", cat="english",
        title="English for GPs",
        short="English for primary care: consultations, telephone triage, referrals and patient education.",
        who="General practitioners whose first language is not English.",
        fmt="Online", length="100 hours", start="Contact us to discuss",
        overview=["This course focuses on the language of primary care, including face-to-face and telephone consultations, referral letters and explaining treatment to patients."],
        outcomes=["Structured, patient-centred consultations", "Clear explanations of tests, diagnoses and treatment",
                  "Confident conversations about medication and side effects", "Clear letters to family doctors and GPs"],
        faqs=[("What level of English do I need to start?",
               "The course is designed for GPs and medical students with an intermediate to advanced level of English. Not sure of your level? Take our free <a href=\"english-level-check.html\">English level check</a>."),
              ("Can medical students join?",
               "Yes. The course is for GPs and medical students."),
              ("Do you offer one-to-one tutoring?",
               "Yes. We offer private one-to-one online tutoring with our experienced tutors. <a href=\"../contact.html\">Contact us</a> for more details.")],
    ),
    dict(
        slug="english-for-radiography", cat="english",
        title="English for radiography",
        short="The English radiographers need to explain procedures, reassure patients and report clearly.",
        who="Radiographers and imaging professionals whose first language is not English.",
        fmt="Online", length="30 hours", start="Contact us to discuss",
        overview=["This 30-hour, online course teaches the English that enables radiographers to enhance their professional communication internationally."],
        outcomes=["Clear patient communication, from taking a history to instructing patients",
                  "Confident English for MRI, CT scans and chest X-rays",
                  "The language of safety, diagnosing and monitoring in radiography",
                  "English to keep up with new research and take part in conferences"],
        faqs=[],
    ),
    dict(
        slug="english-for-pandemics", cat="english",
        title="English for pandemics",
        short="The vocabulary and communication skills needed for infectious disease and public health emergencies.",
        who="Healthcare professionals working in infection control, emergency care or public health.",
        fmt="Online", length="10 hours", start="Contact us to discuss",
        overview=["This 10-hour, online course teaches the English you need to discuss pandemic terminology. It is accredited and certificated by the CPD Standards Office in the UK."],
        outcomes=["The English you need to discuss pandemic terminology"],
        faqs=[],
    ),
    dict(
        slug="medical-terminology", cat="english",
        title="Medical terminology",
        short="Build a solid foundation in English medical vocabulary across body systems and specialties.",
        who="Healthcare professionals and students who want to strengthen their medical vocabulary in English.",
        fmt="Online", length="2 months", start="Contact us to discuss",
        overview=["Learn how medical terms are built from roots, prefixes and suffixes, how they are pronounced and how they translate into everyday English."],
        outcomes=["Hundreds of medical terms covering body parts, symptoms, conditions, treatments and procedures",
                  "How medical terms are formed and the key patterns they use",
                  "How medical terms are pronounced",
                  "How medical terms translate into everyday English"],
        faqs=[],
    ),
    dict(
        slug="medical-academic-writing", cat="english",
        title="Medical academic writing",
        short="Write clear, well-structured essays, reports and dissertations in English for postgraduate study.",
        who="Healthcare professionals preparing for, or already on, an English-language postgraduate course.",
        fmt="Online", length="50 hours", start="Contact us to discuss",
        overview=["The language skills you need to study and work effectively with English language materials at a high level: writing articles, giving presentations, listening to lectures and reading research papers."],
        outcomes=["Skills and strategies to listen to academic talks, give presentations and read academic texts",
                  "The key features of academic writing, so you can write abstracts, articles and research papers clearly",
                  "A wider academic vocabulary",
                  "Deeper knowledge of grammar and structure",
                  "Stronger study skills as an independent learner and researcher"],
        faqs=[],
    ),
    dict(
        slug="writing-for-publication", cat="english",
        title="Writing for publication",
        short="Prepare research papers and case reports for submission to English-language medical journals.",
        who="Healthcare researchers, professionals and students who want to publish in international journals.",
        fmt="Online", length="30 hours", start="Contact us to discuss",
        overview=["A 30-hour course in the structure and language of research articles written in English for international journals."],
        outcomes=["The structure and language of a research article, using the IMRAD convention",
                  "How to write each section: Introduction, Methods, Results and Discussion",
                  "How to write an abstract, choose a journal, write a covering letter and engage with editors",
                  "A clear idea of what you need to do to have your research successfully published"],
        faqs=[],
    ),
    dict(
        slug="english-level-check", cat="english",
        title="English level check",
        short="Find out your current level of English so you can choose the right course.",
        who="Anyone who is unsure which of our English courses suits them.",
        fmt="Online", length="About 20 minutes", start="Any time",
        overview=["A 60-question online test that shows your current level of English on the CEFR scale. Your results are sent to you by email."],
        outcomes=["Your current English level", "A recommended course"],
        faqs=[],
    ),
    # --- Professional development ----------------------------------------
    dict(
        slug="leadership-in-healthcare", cat="professional",
        title="Leadership in healthcare",
        short="An online course with lectures from UCL academics, built around real situations healthcare leaders face.",
        who="Healthcare professionals who lead, or are preparing to lead, teams and services.",
        fmt="Online, blended", length="8 weeks", start="Contact us to discuss",
        overview=[
            "London Medical Exchange has developed this leadership course for healthcare professionals with UCL Global Business School for Health, which delivers the programme.",
            "The course takes a real-world approach to learning, with online lectures delivered by UCL academics. It is supplemented by readings, live online interactive sessions and marked assignments. Much of the learning is directed through real-world case studies and project-based learning from our course lead, a healthcare leadership expert.",
            "The aim is to prepare you for future leadership roles, where you will need to respond and thrive in a changing healthcare context. Using a balance of theory, self-reflection and interaction, the course guides you through the complexities of leadership and gives you an in-depth understanding of strategic leadership in healthcare settings.",
        ],
        outcomes=[
            "A certificate of participation from UCL Global Business School for Health",
            "Frameworks and styles for leading and managing in healthcare",
            "Strategic priorities, a clear vision and action planning",
            "Stakeholder mapping and engagement",
            "Your strengths as a leader, and how to build high-performing teams",
            "A change management strategy, with ways to measure its impact",
        ],
        faqs=[
            ("Will I receive a certificate?", "Yes. On completion you receive a certificate of participation from UCL Global Business School for Health."),
            ("How much time will I need?", "Each module involves about 10 to 12 hours of content over two weeks, including videos, reading and project assignments, plus a weekly live online session with the course lead."),
            ("How am I assessed?", "Through multiple choice quizzes and self-reflection exercises, marked assignments for each module, short written assignments and a final project."),
        ],
    ),
    dict(
        slug="elderly-care-training", cat="professional",
        title="Elderly care training",
        short="Skills and knowledge for the safe, effective care of older people.",
        who="Doctors, nurses, GPs, care workers and care assistants.",
        fmt="Online, via Zoom", length="8 weeks", start="Contact us to discuss",
        overview=[
            "This course has been designed by London Medical Exchange and is delivered by registered nurses.",
            "It equips medical professionals and healthcare workers with the skills and knowledge to care for older people effectively. On completing the 8-week course, participants will be able to deliver the best quality of care to their patients.",
            "The course is certified by City & Guilds UK.",
        ],
        outcomes=[
            "An Assured Professional Certificate in Caregiving from City & Guilds",
            "Safe personal care, nutrition, wound and pressure ulcer care",
            "Safe administration of medication and oxygen therapy",
            "Skills to care for patients with dementia, stroke and heart attack",
            "Emergency first aid, CPR and AED skills",
        ],
        faqs=[
            ("Is this suitable for care workers as well as clinicians?", "Yes. The course is designed for doctors, nurses, GPs, care workers and care assistants."),
            ("How are the lessons delivered?", "Live on Zoom, in English. There are 8 lessons of 2.5 hours each, one a week, with 20 teaching hours in total."),
            ("What certificate will I receive?", "The Assured Professional Certificate in Caregiving, awarded by City &amp; Guilds (UK)."),
        ],
    ),
]

# Courses kept here but not published yet (no content): no page is built and nothing links to them.
HIDDEN_COURSES = set()
ALL_COURSES = COURSES
COURSES = [c for c in COURSES if c["slug"] not in HIDDEN_COURSES]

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
    ("Ruby Han", "Junior Software Engineer"),
]
# Team photos: save the file in assets/img and add "Name": "file.jpg". Portrait photos work best.
# Anyone without one shows the plain studio backdrop (assets/img/team-backdrop.jpg).
TEAM_PHOTOS = {
    "Craig Dookie": "team-craig-dookie.jpg",
    "Dr Burak Salgin": "team-burak-salgin.jpg",
    "Hui Chen": "team-hui-chen.jpg",
    "Theresa Ma": "team-theresa-ma.jpg",
    "Tina Qu": "team-tina-qu.jpg",
    "Meili Chen": "team-meili-chen.jpg",
    "Del Leong": "team-del-leong.jpg",
    "Ruby Han": "team-ruby-han.jpg",
}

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


def enquiry_form(p="", preselect="", enquirer="organisation", heading="Book a consultation", reply_note=True, submit_label="Send enquiry"):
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
    reply = "A member of our team will reply within [[two working days]]. " if reply_note else ""
    return f"""
<div class="form-box" id="enquire">
  <h2>{heading}</h2>
  <p class="meta">{reply}Fields marked <span class="req">*</span> are required.</p>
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
    <div><button class="btn btn-primary" type="submit">{submit_label}</button></div>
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
# Photos on the Services page cards; a service without one shows a blank panel.
SERVICE_IMAGES = {
    "strategy": "strategy-advisory.webp",
    "workforce": "workforce-clinical.jpg",
    "hospital-partnerships": "hospital-partnerships-team.jpg",
    "medical-conferences": "gallery-02.jpg",
    "procurement": "procurement.jpg",
    "managed-services": "managed-services.jpg",
}
SECTOR_ICONS = ["building", "cap", "globe", "device"]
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

TRAINING_SLUGS = ["medical-observership", "medical-student-camp", "leadership-in-healthcare", "elderly-care-training"]
ENGLISH_SLUGS = ["english-for-doctors", "english-for-nurses", "english-for-gps", "english-for-radiography",
                 "english-for-pandemics", "medical-terminology", "medical-academic-writing",
                 "writing-for-publication", "ielts-preparation", "english-level-check"]


def _course(slug):
    return next(c for c in COURSES if c["slug"] == slug)


def mega(p, key, label, intro, links, current=False):
    items = "".join((f'<a href="{p}{href}">' if href else '<a aria-disabled="true">')   # no href: shown, not clickable
                    + f'<strong>{e(t)}</strong><span>{e(d)}</span></a>' for t, href, d in links)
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
    training = [(plain(c["title"]), None if c["slug"] in HIDDEN_COURSES else course_url(c), c["short"])
                for c in (next(x for x in ALL_COURSES if x["slug"] == sl) for sl in TRAINING_SLUGS)]
    english = [(plain(_course(s)["title"]), course_url(_course(s)), _course(s)["short"]) for s in ENGLISH_SLUGS]
    # Which menu item to highlight: course pages pass active="courses/<slug>.html"
    slug = active[len("courses/"):-len(".html")] if active.startswith("courses/") else ""
    edu_active = slug in TRAINING_SLUGS
    english_active = slug in ENGLISH_SLUGS
    oet_cur = ' aria-current="page"' if slug == "oet-preparation" else ""
    nav = f"""
      <a href="{p}{course_url(_course('postgraduate-courses'))}"{' aria-current="page"' if slug == 'postgraduate-courses' else ''}>Postgraduate Courses</a>
      {mega(p, 'training', 'Healthcare Training', 'Clinical observerships and professional development for doctors, nurses and healthcare teams.', training, edu_active)}
      <a href="{p}{course_url(_course('oet-preparation'))}"{oet_cur}>OET</a>
      {mega(p, 'english', 'Medical English', 'The English used in real clinical settings, and preparation for the exams you need to work abroad.', english, english_active)}
      <a href="{p}consultancy.html"{cur('consultancy.html')}>Services</a>
      <a href="{p}about.html"{cur('about.html')}>Who We Are</a>
      <a class="btn nav-contact" href="{p}contact.html"{cur('contact.html')}>Contact Us</a>"""
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="{p}index.html" aria-label="London Medical Exchange home">
      <img class="full on-light" src="{p}assets/logo-colour.png" width="475" height="319" alt="London Medical Exchange">
      <img class="short on-light" src="{p}assets/lme-colour.png" width="332" height="196" alt="">
    </a>
    <div class="head-right">
      <div class="langbar" aria-label="Language"><!--LANGBAR--></div>
      <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav class="nav" id="site-nav" aria-label="Main">{nav}
        <div class="langbar langbar-m" aria-label="Language"><!--LANGBAR--></div>
      </nav>
    </div>
  </div>
</header>"""


LINKEDIN_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 11-.01 5 2.5 2.5 0 01.01-5zM3 9.75h4V21H3zM9.5 9.75h3.8v1.6h.06c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5c0-1.2-.02-2.73-1.66-2.73-1.67 0-1.92 1.3-1.92 2.64V21h-4z"/></svg>'
YOUTUBE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 7.2a3 3 0 00-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 001 7.2 31 31 0 00.5 12a31 31 0 00.5 4.8 3 3 0 002.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 002.1-2.1 31 31 0 00.5-4.8 31 31 0 00-.5-4.8zM9.7 15.1V8.9l5.8 3.1z"/></svg>'


def footer(p):
    c = CONFIG
    edu = [("Medical Observership", course_url(_course("medical-observership"))),
           ("Medical English", "education.html#english"),
           ("Leadership in Healthcare", course_url(_course("leadership-in-healthcare"))),
           ("Elderly Care Training", course_url(_course("elderly-care-training"))),
           ("OET Preparation", course_url(_course("oet-preparation")))]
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
      <div><h2>Education and training</h2><ul>{edu_html}</ul></div>
      <div><h2>Services</h2>
        <a class="mini" href="{p}consultancy.html#hospital-partnerships"><img src="{p}assets/img/hospital-partnerships.jpg" alt="" loading="lazy"><div><strong>Hospital Partnerships</strong><span>Read more →</span></div></a>
        <a class="mini" href="{p}consultancy.html#medical-conferences"><img src="{p}assets/img/medical-conferences.jpg" alt="" loading="lazy"><div><strong>Medical Conferences</strong><span>Read more →</span></div></a>
        <a class="mini" href="{p}consultancy.html"><img src="{p}assets/img/gallery-01.jpg" alt="" loading="lazy"><div><strong>Consultancy</strong><span>Read more →</span></div></a>
      </div>
      <div><h2>Company</h2><ul><li><a href="{p}about.html">Who We Are</a></li><li><a href="{p}privacy.html">Privacy Policy</a></li></ul>
        <div class="social"><a href="{c['linkedin']}" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn (opens in a new tab)">{LINKEDIN_SVG}</a><a href="{c['youtube']}" target="_blank" rel="noopener noreferrer" aria-label="YouTube (opens in a new tab)">{YOUTUBE_SVG}</a></div>
      </div>
      <div><h2>Contact us</h2>
        <div class="qrs">
          <figure><img src="{p}assets/img/qr-wechat.png" width="360" height="352" alt="WeChat QR code for London Medical Exchange" loading="lazy"><figcaption>WeChat</figcaption></figure>
          <figure><img src="{p}assets/img/qr-whatsapp.png" width="360" height="360" alt="WhatsApp QR code for London Medical Exchange" loading="lazy"><figcaption>WhatsApp</figcaption></figure>
        </div>
        <p style="margin-top:22px">London Medical Exchange brings together health professionals to deliver outstanding service, from education to medical consultancy.</p>
      </div>
    </div>
    <div class="footer-legal">
      <p>© {c['year']} {c['legal_name']}. Registered in England and Wales, company number {c['company_number']}.</p>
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
<link rel="stylesheet" href="{p}assets/site.css?v={CSS_V}">
{hero_style}
</head>
<body>
{header(p, active)}
<main id="main">
{body}
</main>
{footer(p)}
<script src="{p}assets/site.js?v={JS_V}" defer></script>
</body>
</html>
"""
    dest = OUT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(tbc(doc), encoding="utf-8")


def cta_band(p, title="Let's talk about <span class=\"accent\">your next project.</span>",
             text="Tell us about your organisation and goals. A senior member of our team will be in touch within [[two working days]].",
             enquirer="organisation", button="Book a consultation", big=False):
    para = f"<p>{text}</p>" if text else ""
    return f"""<section class="cta-band{' cta-big' if big else ''}"><div class="wrap">
  <div><h2>{title}</h2>{para}</div>
  <div class="actions">{btn(f'{p}contact.html?type={enquirer}', button, 'btn-accent')}
  <a class="btn btn-glass" href="tel:{CONFIG['phone_link']}">Call {CONFIG['phone']}</a></div>
</div></section>"""


EDU_CTA = dict(title='Not sure which programme <span class="accent">is right for you?</span>',
               text="Tell us about your experience and goals, and we'll recommend the best route.",
               enquirer="individual", button="Send an enquiry")


def page_head(eyebrow, line1, line2, lead, crumbs=""):
    return f"""<section class="course-hero no-photo page-hero"><div class="wrap doc-wrap">
  {crumbs}<p class="eyebrow">{eyebrow}</p>
  <h1>{line1}<span class="accent">{line2}</span></h1>
  {f'<p class="lead">{lead}</p>' if lead else ""}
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


def process_timeline(steps):
    """Services page: numbered points on a line; clicking one shows its description,
    and clicking it again hides it. Other steps are left as they are."""
    items = []
    for i, (t, d) in enumerate(steps):
        on = i == 0
        items.append(f"""<li class="proc-step{' on open' if on else ''}">
  <h3><button type="button" aria-expanded="{'true' if on else 'false'}" aria-controls="proc-{i + 1}">
    <span class="proc-stage" aria-hidden="true"><span class="proc-num">{i + 1:02d}</span><span class="proc-dot"></span></span>
    <span class="proc-title">{e(t)}</span></button></h3>
  <p id="proc-{i + 1}">{e(d)}</p></li>""")
    return f'<ol class="proc" style="--n:{len(steps)}">{"".join(items)}</ol>'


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
    def prog_card(slug, title, text, ic, photo=None):
        c = _course(slug)
        media = (f'<img src="assets/img/{photo}" alt="" loading="lazy">' if photo
                 else f'<span class="prog-ph">{icon(ic)}</span>')   # placeholder until a photo is supplied
        return f"""<a class="prog-card" href="{course_url(c)}">
  <div class="prog-media">{media}<span class="prog-go" aria-hidden="true">{ARROW}</span></div>
  <div class="prog-body"><h3>{e(title)}</h3><p>{e(text)}</p></div>
</a>"""
    # Photos for the focus carousel (drag, or use the buttons underneath).
    gal = "".join(f'<figure class="fc-item"><img src="assets/img/{f}" alt="{e(alt)}" loading="lazy" draggable="false"></figure>' for f, alt, _ in GALLERY)
    body = f"""
<section class="photo-hero">
  <video class="hero-video" autoplay muted loop playsinline preload="auto" poster="assets/img/hero-london.jpg" aria-hidden="true"><source src="assets/img/web.mp4" type="video/mp4"></video>
  <div class="wrap">
    <p class="strap">Innovation<b>|</b>MedTech<b>|</b>Education<b>|</b>Conferences</p>
    <h1>Innovation for <span class="accent">improved healthcare</span></h1>
    <p class="lead">By sharing knowledge, resources and best practice, we can work together to create a healthier world for all.</p>
    <div class="actions">
      {btn('contact.html?type=organisation', 'Grow your organisation with LME', 'btn-accent')}
      <a class="btn btn-glass" href="education.html">Explore our programmes</a>
    </div>
  </div>
</section>

<section class="block tint home-consult"><div class="wrap wide cs-grid">
  <article class="feat cs-col cs-brand">
    <div class="feat-media"><span class="feat-dot" aria-hidden="true"></span><div class="cs-logo"><img src="assets/lme-colour.png" width="332" height="196" alt="London Medical Exchange"></div></div>
    <div class="feat-body">
      <p class="eyebrow rule">Consultancy</p>
      <h2>Managed healthcare <span class="accent">services</span></h2>
      <p>Our managed services help hospitals, institutions and organisations achieve lasting value through flexibility, expertise and strategic support. We provide comprehensive consultancy and tailored solutions, giving you access to the knowledge and resources needed to improve healthcare outcomes.</p>
      {btn('consultancy.html', 'Start today', 'btn-primary feat-btn')}
    </div>
  </article>
  <article class="feat cs-col">
    <div class="feat-media"><span class="feat-dot" aria-hidden="true"></span><img src="assets/img/hospital-partnerships.jpg" alt="Aerial view of a modern hospital campus" loading="lazy"></div>
    <div class="feat-body">
      <p class="eyebrow rule">Services</p>
      <h3>Hospital <span class="accent">partnerships</span></h3>
      <p>Our partnership programme gives hospitals exclusive access to medical conferences, medical devices and consultancy, so your teams stay up to date with the latest advances and can draw on expert guidance from industry professionals.</p>
      {btn('consultancy.html?open=hospital-partnerships#hospital-partnerships', 'Read more', 'btn-ghost feat-btn')}
    </div>
  </article>
  <article class="feat cs-col flip">
    <div class="feat-media"><span class="feat-dot" aria-hidden="true"></span><img src="assets/img/medical-conferences.jpg" alt="Audience at a medical conference" loading="lazy"></div>
    <div class="feat-body">
      <p class="eyebrow rule">Services</p>
      <h3>Medical <span class="accent">conferences</span></h3>
      <p>We specialise in helping you plan and run successful medical conferences. Our experienced team provides full support and expert guidance, from logistics and speaker management to attendee engagement, so your event runs smoothly and makes an impact.</p>
      {btn('consultancy.html?open=medical-conferences#medical-conferences', 'Read more', 'btn-ghost feat-btn')}
    </div>
  </article>
</div></section>

<section class="block home-gallery"><div class="wrap">
  <div class="gal-head">
    <p class="eyebrow">Partnerships and events</p>
    <h2>Working together <span class="accent">across the UK and China.</span></h2>
    <p>Symposiums, signing ceremonies, hospital visits and study camps with our partners.</p>
  </div>
</div>
<div class="fc-stage" tabindex="0" aria-label="Photos of partnerships and events. Drag, or use the arrow keys, to move.">
  <div class="fc-track">{gal}</div>
</div>
<div class="gallery-nav fc-nav"><button type="button" class="fc-arrow" data-dir="-1" aria-label="Move photos left"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><button type="button" class="fc-dots" aria-label="Pause the slideshow" aria-pressed="false"><i></i><i></i><i></i></button><button type="button" class="fc-arrow" data-dir="1" aria-label="Move photos right"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div>
</section>

<section class="block tint home-progs"><div class="wrap prog-wrap">
  <div class="prog-head">
    <p class="eyebrow">Education and training</p>
    <h2>Programmes for <span class="accent">healthcare professionals.</span></h2>
  </div>
  <div class="prog-row">
    {prog_card('english-for-doctors', 'Medical English training courses', 'Communicating accurately and effectively is critical to patients’ safety, care and wellbeing.', 'book', 'medical-english.jpg')}
    {prog_card('elderly-care-training', 'Elderly care training for healthcare professionals', 'Equips doctors, nurses and care workers with the skills and knowledge to care for older people safely and effectively.', 'workforce', 'elderly-care.jpg')}
    {prog_card('medical-observership', 'Medical Observership Programme', 'A clinical placement where doctors and nurses observe and learn alongside UK clinicians in their own specialty.', 'stethoscope', 'clinical-training.jpg')}
    {prog_card('leadership-in-healthcare', 'Leadership for healthcare professionals', 'A practical, real-world course for healthcare leaders, with online lectures from UCL academics.', 'chart', 'leadership-home.jpg')}
  </div>
  <p class="prog-all">{btn('education.html', f'See All {len(COURSES)} Programmes', 'btn-primary consult-btn')}</p>
</div></section>

{cta_band('', text='', big=True)}
"""
    page("index.html", "London Medical Exchange | Healthcare consultancy, education and conferences",
         "London Medical Exchange brings together health professionals to deliver outstanding service, from medical education and clinical observerships to healthcare consultancy, hospital partnerships and medical conferences.",
         body)


def build_consultancy():
    rows = [f"""<article class="svc-card" id="private-patients">
  <div class="svc-media"><img src="assets/img/private-patients.jpg" alt="" loading="lazy"></div>
  <div class="svc-body">
    <div class="svc-top">
    <h2><span>Private Patients</span></h2>
    <p class="svc-desc">Through EASON Private Healthcare, we connect international patients with trusted private hospitals in China, with support from first enquiry to treatment.</p>
    <p class="small-note"><span class="pill-tag">Ideal for</span> &nbsp;International patients</p>
    </div>
    <details class="svc-more"><summary>What we do<span class="plus" aria-hidden="true"></span></summary>
      <ul class="ticks"><li>Matching patients with approved private hospitals in China</li><li>Online consultations and second opinions</li><li>Written treatment proposals to compare</li><li>Concierge support from booking to treatment</li></ul></details>
    <p class="svc-cta"><a class="btn svc-btn" href="https://easonhealthcare.com/" target="_blank" rel="noopener">Visit website {ARROW}</a></p>
  </div>
</article>"""]
    for s in CONSULTANCY:
        pts = "".join(f"<li>{e(x)}</li>" for x in s["points"])
        img = SERVICE_IMAGES.get(s["slug"])
        media = (f'<img src="assets/img/{img}" alt="" loading="lazy">' if img else "")
        rows.append(f"""<article class="svc-card" id="{s['slug']}">
  <div class="svc-media">{media}</div>
  <div class="svc-body">
    <div class="svc-top">
    <h2><span>{e(' '.join(w[:1].upper() + w[1:] for w in s['title'].split()))}</span></h2>
    <p class="svc-desc">{e(s['short'])}</p>
    <p class="small-note"><span class="pill-tag">Ideal for</span> &nbsp;{e(IDEAL_FOR[s['slug']])}</p>
    </div>
    <details class="svc-more"><summary>What we do<span class="plus" aria-hidden="true"></span></summary>
      <ul class="ticks">{pts}</ul></details>
    <p class="svc-cta">{btn(f"contact.html?type=organisation&amp;course={s['slug']}", 'Discuss your requirements', 'svc-btn')}</p>
  </div>
</article>""")
    body = f"""
{page_head('Consultancy', 'Healthcare consultancy ', 'services.',
           'We work with hospitals, universities and healthcare organisations to plan, improve and deliver, bringing UK healthcare expertise to every engagement.')}
<div class="svc-layout">
<aside class="svc-side"><nav class="svc-nav" aria-label="On this page">
  <p class="svc-nav-title">Services</p>
  <ul>
    <li><a href="#top" data-target="svc-all">All services</a></li>
    <li><a href="#who-we-work-with" data-target="who-we-work-with">Who we work with</a></li>
    <li><a href="#how-we-work" data-target="how-we-work">How we work</a></li>
  </ul>
</nav></aside>
<section class="block tint" id="svc-all"><div class="wrap svc-wrap"><div class="svc-grid">{''.join(rows)}</div></div></section>
<section class="block dark svc-anchor" id="who-we-work-with"><div class="wrap svc-wrap">
  {section_head('Who we work with', 'Partners to organisations ', 'across healthcare.',
                "We tailor every engagement to the organisation we're working with and the outcomes it needs.")}
  <div class="grid grid-4">{sector_cards()}</div>
</div></section>
<section class="block svc-anchor" id="how-we-work"><div class="wrap svc-wrap">
  <div class="proc-head"><p class="eyebrow">How we work</p><h2>A clear, <span class="accent">collaborative process.</span></h2></div>
  {process_timeline(PROCESS)}
  <p class="proc-foot">Every engagement starts with listening. We agree the scope and outcomes with you before any work begins.</p>
  <p class="proc-cta">{btn('contact.html?type=organisation', 'Book A Consultation', 'svc-btn')}</p>
</div></section>
</div>
"""
    page("consultancy.html", "Healthcare consultancy services",
         "Strategy and advisory, workforce development, hospital partnerships, medical conferences, medical technology and procurement, and managed healthcare services from London Medical Exchange.",
         body, active="consultancy.html")


def edu_card(c, p=""):
    """Education page card: two soft circles that swap corners on hover; hidden courses show 'Coming soon' and do not link."""
    soon = c["slug"] in HIDDEN_COURSES
    inner = f"""<span class="ec-dot ec-dot-a" aria-hidden="true"></span><span class="ec-dot ec-dot-b" aria-hidden="true"></span>
  {'<span class="ec-ribbon">Coming soon</span>' if soon else ''}
  <h3>{e(plain(c['title']))}</h3>
  <p class="ec-text">{e(c['short'])}</p>
  <div class="ec-foot">
    {'' if soon else f'<p class="ec-meta"><span>{tbc(e(c["fmt"].split(",")[0]))}</span><span>{tbc(e(c["length"].split(",")[0]))}</span></p>'}
    {'<span class="ec-go">Details to follow</span>' if soon else f'<span class="ec-go">View programme {CIRCLE_ARROW}</span>'}
  </div>"""
    if soon:
        return f'<div class="ec-card is-soon">{inner}</div>'
    return f'<a class="ec-card" href="{p}{course_url(c)}">{inner}</a>'


def english_group_card(p=""):
    """A Related programmes card for the whole Medical English group: opens that section of the Education page."""
    n = sum(1 for c in ALL_COURSES if c["cat"] == "english")
    return f"""<a class="ec-card" href="{p}education.html#english"><span class="ec-dot ec-dot-a" aria-hidden="true"></span><span class="ec-dot ec-dot-b" aria-hidden="true"></span>
  <h3>Medical English training</h3>
  <p class="ec-text">Online English courses for doctors, nurses and other healthcare professionals, from medical terminology to OET and IELTS preparation.</p>
  <div class="ec-foot">
    <p class="ec-meta"><span>Online</span><span>{n} courses</span></p>
    <span class="ec-go">View courses {CIRCLE_ARROW}</span>
  </div></a>"""


# Photo for each programme card on the Education page: the course page's own cover where it has one
EDU_CARD_IMG = {
    "postgraduate-courses": "queens-building.jpg", "medical-observership": "edu-observership.jpg",
    "medical-student-camp": "alder-hey-entrance.jpg", "oet-preparation": "edu-oet.jpg",
    "ielts-preparation": "ielts-hero.jpg", "english-level-check": "edu-level-check.jpg",
    "english-for-doctors": "efd-hero.jpg", "english-for-nurses": "nurses-hero.jpg", "english-for-gps": "edu-gps.jpg",
    "english-for-radiography": "edu-radiography.jpg", "english-for-pandemics": "edu-pandemics.jpg",
    "medical-terminology": "edu-terminology.jpg", "medical-academic-writing": "academic-writing-hero.jpg",
    "writing-for-publication": "publication-hero.png", "leadership-in-healthcare": "edu-leadership.jpg",
    "elderly-care-training": "elderly-care-hero.jpg",
}


EDU_CARD_POS = {"oet-preparation": "left center"}   # keep the people in view on wide photos


def img_card(c):
    """Education page card: photo on top, then title, description, format and length, and a button
    (Uiverse.io by Yaya12085, adapted). The whole card is one link."""
    img = EDU_CARD_IMG.get(c["slug"])
    pos = EDU_CARD_POS.get(c["slug"])
    media = (f'<img src="assets/img/{img}" alt="" loading="lazy"{f' style="object-position:{pos}"' if pos else ""}>' if img else "")
    return f"""<a class="ic-card" href="{course_url(c)}">
  <span class="ic-image">{media}</span>
  <span class="ic-content">
    <span class="ic-title">{e(plain(c['title']))}</span>
    <span class="ic-desc">{e(c['short'])}</span>
    <span class="ic-meta"><span>{tbc(e(c["fmt"].split(",")[0]))}</span><span>{tbc(e(c["length"].split(",")[0]))}</span></span>
    <span class="ic-action">View programme <span aria-hidden="true">→</span></span>
  </span>
</a>"""


EDU_ORDER = ["clinical", "professional", "english", "postgraduate"]
# Medical English has many courses, so the Education page splits it into smaller rows.
EDU_SUBGROUPS = {"english": [
    ("Exams and assessment", ["oet-preparation", "ielts-preparation", "english-level-check"]),
    ("English for your profession", ["english-for-doctors", "english-for-nurses", "english-for-gps",
                                     "english-for-radiography", "english-for-pandemics"]),
    ("Medical language and writing", ["medical-terminology", "medical-academic-writing", "writing-for-publication"]),
]}


def build_education():
    groups = []
    cats = {k: (l, i) for k, l, i in CATEGORIES}
    for key in EDU_ORDER:
        label, intro = cats[key]
        first, _, rest = label.partition(" ")
        if key in EDU_SUBGROUPS:
            inner = "".join(
                f'<div class="ec-sub"><h3 class="ec-sub-t">{e(t)}</h3><div class="ic-grid">'
                + "".join(img_card(next(c for c in ALL_COURSES if c["slug"] == sl)) for sl in slugs)
                + '</div></div>' for t, slugs in EDU_SUBGROUPS[key])
        else:
            inner = '<div class="ic-grid">' + "".join(img_card(c) for c in ALL_COURSES if c["cat"] == key) + '</div>'
        groups.append(f"""<div class="course-group ec-group" id="{key}">
  <div class="ec-head"><h2>{e(first)} <span class="accent">{e(rest)}</span></h2><p>{e(intro)}</p></div>
  {inner}</div>""")
    body = f"""
{page_head('Education and training', 'Education for ', 'healthcare professionals.',
           'Postgraduate study, clinical experience, medical English and professional development, for individual clinicians and for groups from partner organisations.')}
<section class="block tint"><div class="wrap ec-wrap">
  <!-- Card style from Uiverse.io by Yaya12085 - https://uiverse.io/Yaya12085/little-puma-29
       MIT License, Copyright (c) Yaya12085 (Yaya Mohamed) -->
  {''.join(groups)}
  <div class="ec-team">
    <div class="ec-team-h"><p class="ec-team-k">For hospitals and organisations</p>
      <h2>Training <span class="accent">a team?</span></h2></div>
    <div class="ec-team-b">
      <p>We design tailored programmes for hospitals and organisations, combining courses, observerships and leadership development.</p>
      <ul class="ec-team-l"><li>Courses</li><li>Observerships</li><li>Leadership development</li></ul>
      {btn('consultancy.html#workforce', 'Workforce development')}
    </div>
  </div>
</div></section>
{cta_band('', **EDU_CTA)}
"""
    page("education.html", "Education and training",
         "Education and training for healthcare professionals: online postgraduate study, clinical observerships in London, medical English, OET and IELTS preparation, and professional development.",
         body, active="education.html")


# English for doctors: full course content, from the current LME website
EFD_OVERVIEW = [
    "Communicating accurately and effectively is critical to the safety, care and wellbeing of patients.",
    "This 100-hour, online course teaches the English that enables international doctors to deliver outstanding levels of practice and care, build strong relationships with patients and colleagues, and lead and participate in successful healthcare teams.",
    "The course is designed for doctors and medical students with an upper-intermediate or advanced (B2 or C1) level of English who work or study in English.",
]
EFD_UNITS = [
    ("Around the Hospital", ["On the ward", "Hospital staff, inc. allied health professionals", "Introducing yourself to patients", "The body: anterior, posterior", "Glossary of body terms"]),
    ("Patient Admission", ["Clerking a patient", "Non-verbal communication", "Therapeutic listening", "Wounds and burns", "Hospital charts: patient admission form", "Writing a patient file note"]),
    ("Taking Observations", ["Blood pressure and pulse", "Temperature", "Neurological changes", "Hospital charts: Early Warning Score", "The body: the arm, hands", "The body: skin, nails, hair"]),
    ("Past Medical History", ["Patient centred care", "Allergies and adverse drug reactions", "Taking a sexual history", "Substance misuse", "Describing dementia", "Challenging behaviours in the elderly", "The body: the chest"]),
    ("Interviewing a Patient", ["The language used in healthcare", "Conducting patient interviews", "The Calgary–Cambridge Observation Guide", "Asking different types of questions", "Cardiovascular conditions", "Respiratory symptoms and conditions", "Describing strokes", "The body: the nose, head, face"]),
    ("Discussing Surgery", ["Surgical procedures", "Cosmetic surgery", "Hospital chart: VTE", "Arthritis", "The body: hips, thighs, legs", "The body: shoulders", "Using SBAR"]),
    ("Talking about Pain", ["Types of pain", "Pain severity", "Pain location", "Using pain scales", "Chronic back pain", "The body: muscles, tendons, bones, ligaments"]),
    ("Pre-operative Care", ["Consent, infection control, MRSA", "Pre-operative investigations", "Assessing level of risk: anaesthesia", "Healthcare acquired infections", "The kidneys, fluid loss, dehydration", "Inserting an IV cannula", "IV fluid"]),
    ("Examining a Patient", ["Patient confidentiality", "Putting a patient at ease", "The female reproductive system", "Doing an internal examination", "Protecting vulnerable patients", "Writing GP letters"]),
    ("Post-operative Care", ["Giving a post-operative handover", "Endocrine disorders: subtotal thyroidectomy", "Wound infections", "Hospital charts: sepsis screening tool", "Suggesting lifestyle changes", "The body: mouth, eyes, the senses", "Writing a discharge letter"]),
    ("Explaining Tests", ["Blood tests, taking a blood sample", "Radiological tests", "Testing for tuberculosis", "Cervical smear tests", "Taking a urine specimen", "Diabetes tests", "Hospital forms: pathology forms", "The body: the ear"]),
    ("Discussing a Diagnosis", ["Discussing different diagnoses", "Discussing injuries", "Discussing IBS", "Infectious diseases and conditions", "Answering a bleep", "The body: intestines, abdomen", "The body: feet, ankles"]),
    ("Oncology and End-of-Life Care", ["Types of cancers", "Oncology and chemotherapy", "Radiotherapy", "The breast and breast cancer", "Cancer of the cervix", "Lung cancer", "Palliative care", "End-of-life care", "Hospital charts: DNAR order"]),
    ("Explaining Treatment", ["Managing diabetes", "Managing constipation", "Managing urinary incontinence", "Managing asthma", "Stoma therapy", "Administering medications, PCA", "Hospital charts: controlled drugs, oxygen therapy", "Writing a discharge letter"]),
]


def build_english_for_doctors(c):
    """English for doctors: photo header with a Key details bar, overview, and the 14 course units
    (seven titles on each side; the chosen unit's topics show in the middle)."""
    p = "../"
    apply = f"{p}contact.html?type=individual&amp;course={c['slug']}"

    def tab(i, t):
        on = ' aria-selected="true"' if i == 0 else ' aria-selected="false" tabindex="-1"'
        return f'<button type="button" class="unit-tab" role="tab" id="unit-tab-{i}" aria-controls="unit-{i}"{on}><span>{e(t)}</span></button>'
    half = (len(EFD_UNITS) + 1) // 2
    left = "".join(tab(i, t) for i, (t, _) in enumerate(EFD_UNITS[:half]))
    right = "".join(tab(i + half, t) for i, (t, _) in enumerate(EFD_UNITS[half:]))
    panels = "".join(
        f'<div class="unit-panel" role="tabpanel" id="unit-{i}" aria-labelledby="unit-tab-{i}">'
        f'<h3>{e(t)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in items)}</ul></div>'
        for i, (t, items) in enumerate(EFD_UNITS))
    details = "".join(f'<div class="kd-item"><dt>{l}</dt><dd>{v}</dd></div>' for l, v in [
        ("Format", e(c['fmt'])), ("Length", e(c['length'])), ("Level", "B2–C1"),
        ("Starts", e(c['start']))])
    related = [x for x in COURSES if x["cat"] == c["cat"] and x["slug"] != c["slug"]][:3]
    rel = "".join(edu_card(x, p) for x in related)
    body = f"""
<section class="course-hero" style="background-image:url('{p}assets/img/efd-hero.jpg')"><div class="wrap doc-wrap">
  <p class="crumbs"><a href="{p}education.html">Education and training</a> › <a href="{p}education.html#english">Medical English</a></p>
  <p class="eyebrow">Medical English</p>
  <h1>Online English <span class="accent">for doctors.</span></h1>
  <p class="lead">Helping healthcare professionals improve their medical English.</p>
</div></section>
<div class="wrap doc-wrap kd-wrap">
  <div class="key-details" aria-label="Key details">
    <p class="kd-title">Key details</p>
    <dl class="kd-list">{details}</dl>
    <a class="btn btn-primary kd-btn" href="{apply}">Apply or enquire {ARROW}</a>
  </div>
</div>
<section class="block tint doc-section"><div class="wrap doc-wrap">
  <section id="overview" class="doc-block doc-overview">
    <div>
      <p class="eyebrow doc-label">Course overview</p>
      <h2>English that helps you <span class="accent">care for patients.</span></h2>
      <p class="doc-lead">{e(EFD_OVERVIEW[0])}</p>
      <p>{e(EFD_OVERVIEW[1])}</p>
      <p>{e(EFD_OVERVIEW[2])}</p>
    </div>
    <div class="doc-photo"><img src="../assets/img/efd-online.jpg" alt="A doctor taking an online medical English class on a laptop" loading="lazy"></div>
  </section>
  <section id="content" class="doc-block doc-content">
    <p class="eyebrow doc-label">Online course content</p>
    <h2>{len(EFD_UNITS)} units, <span class="accent">ward to discharge.</span></h2>
    <div class="units-x">
      <div class="unit-tabs left" role="tablist" aria-label="Course units">{left}</div>
      <div class="unit-stage"><span class="unit-blob" aria-hidden="true"></span>{panels}</div>
      <div class="unit-tabs right" role="tablist" aria-label="Course units, continued">{right}</div>
    </div>
  </section>
</div></section>
<section class="block white"><div class="wrap">
  {section_head("Related programmes", "You may also ", "be interested in.")}
  <div class="ec-grid ec-grid-rel">{rel}</div>
</div></section>
"""
    page(f"courses/{c['slug']}.html", plain(c["title"]), c["short"] + " " + plain(c["who"]), body,
         active=f"courses/{c['slug']}.html")



EFN_OVERVIEW = [
    "Communicating accurately and effectively is critical to the safety, care and wellbeing of patients.",
    "This 100-hour, online course teaches the English that nursing professionals and students need to communicate effectively in all essential situations at work, including key patient interactions, clinical pathways, giving accurate handovers, drugs calculations, post-operative and end-of-life care.",
    "The course is designed for nurses with intermediate (B1–B2) level of English who work or study in English. The course is easy to use, enjoyable and, above all, practical.",
]
EFN_UNITS = [
    ("Introducing yourself and saying what you do", ["Welcoming a patient", "Talking to patients and colleagues", "Describing your role and responsibilities", "Staff in the hospital", "Medical terminology", "Everyday healthcare language", "Hospital charts: patient admission form"]),
    ("Talking about pain", ["Types of pain", "Pain severity and location", "Administering pain medication", "Types of pain killers, side effects", "Chronic pain: osteoarthritis", "Hospital charts: pain scales", "The body: anterior and posterior"]),
    ("Infection control", ["PPE, micro-organisms, HCAIs", "Taking a blood sample", "Taking a temperature, abnormal readings", "Wound infections, burns chart", "Isolation nursing", "Hospital chart: wound care chart", "The body: skin, nails, hair"]),
    ("Intravenous therapy and IV injections", ["IV equipment, needle stick injuries", "Administering IV fluids", "Checking and giving an IV antibiotic; VIP scores", "Drug calculations", "Talking about clinical pathways", "Hospital charts: fluid balance chart", "The body: arms and hands"]),
    ("Administration of medications", ["Types of medication", "Checking drugs, dose, frequency, allergies", "Discussing side effects and precautions", "Medication and the elderly", "Putting in eye drops and eye ointment", "Hospital charts: drug charts", "The body: ears and eyes"]),
    ("Pressure area care", ["Pressure ulcers and ulcer stages", "Changing a patient’s position", "Intentional rounding", "Pressure area care of wheelchair-bound patients", "Waterlow pressure area assessment tool", "The body: lower back and buttocks"]),
    ("Injuries and falls", ["Falls and injuries", "Sprains, strains, fractures and dislocations", "Care of a patient with a plaster cast", "Giving a handover", "Writing an incident report", "Hospital charts: Falls Risk Assessment", "The body: legs, thighs, hips, feet"]),
    ("Breathing difficulties", ["Respiration and respiratory difficulties", "Breathing equipment", "Asthma: types of inhalers and nebulisers", "Upper respiratory tract infections", "Discussing lifestyle changes", "Hospital charts: oxygen prescription", "The body: the chest"]),
    ("Post-operative care", ["Vocabulary of post-operative care", "Taking a handover in Recovery", "Explaining discharge information", "Managing phone enquiries", "Using SBAR to communicate with colleagues", "Hospital documentation: district nurse referral", "The body: the abdomen"]),
    ("End-of-life care", ["Types of cancer and cancer treatment", "Talking about chemotherapy side effects", "Managing unpleasant symptoms post-radiotherapy", "Palliative care", "Supporting relatives", "Hospital charts: DNAR orders", "The body: mouth and throat"]),
]


def build_english_units_page(c, units, overview, hero, who_for, level, h2_overview, h2_units, photo=None, gain_first=False, show_faqs=True, content_html=None, photo_cls="", level_label="Level", h1=None, lead="Helping healthcare professionals improve their medical English.", hero_aside="", hero_cls="", side_html=None, eyebrow="Medical English", crumb=("english", "Medical English"), overview_pre="", after_html="", units_word="units", content_label="Online course content", before_html="", extra_rel="", top_html=""):
    """English for nurses / GPs: the English for doctors layout (photo header, Key details, overview,
    course units split across two sides). The overview sits beside a photo, or beside What you'll gain
    when gain_first; otherwise FAQs and What you'll gain come after the units."""
    p = "../"
    apply = f"{p}contact.html?type=individual&amp;course={c['slug']}"

    def tab(i, t):
        on = ' aria-selected="true"' if i == 0 else ' aria-selected="false" tabindex="-1"'
        return f'<button type="button" class="unit-tab" role="tab" id="unit-tab-{i}" aria-controls="unit-{i}"{on}><span>{e(t)}</span></button>'
    half = (len(units) + 1) // 2
    left = "".join(tab(i, t) for i, (t, _) in enumerate(units[:half]))
    right = "".join(tab(i + half, t) for i, (t, _) in enumerate(units[half:]))
    panels = "".join(
        f'<div class="unit-panel" role="tabpanel" id="unit-{i}" aria-labelledby="unit-tab-{i}">'
        f'<h3>{e(t)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in items)}</ul></div>'
        for i, (t, items) in enumerate(units))
    details = "".join(f'<div class="kd-item"><dt>{l}</dt><dd>{v}</dd></div>' for l, v in [
        ("Format", e(c['fmt'])), ("Length", e(c['length'])), (level_label, level),
        ("Starts", e(c['start']))] if v is not None)
    faqs = "".join(f'<details class="cm-faq" name="faq-{c["slug"]}"><summary>{e(q)}<span class="plus" aria-hidden="true"></span></summary>{a if a.startswith("<ul") else f"<p>{a}</p>"}</details>'
                   for q, a in c["faqs"])   # answers are trusted HTML (they hold links or a list)
    outcomes = "".join(f"<li>{e(t)}</li>" for t in c["outcomes"])
    gain = f"""<div class="oet-gain-wrap">
      <div class="cm-gain oet-gain">
        <span class="oet-gain-dots" aria-hidden="true"></span>
        <p class="eyebrow doc-label">What you'll gain</p>
        <ul>{outcomes}</ul>
      </div>
    </div>"""
    faq_box = f"""<div class="cm-faqs faq-x">
      <p class="eyebrow doc-label">Frequently asked questions</p>
      {faqs}
    </div>"""
    overview_html = "\n      ".join([f'<p class="doc-lead">{e(overview[0])}</p>'] + [f"<p>{e(t)}</p>" for t in overview[1:]])
    if side_html is not None:
        side = side_html
        bottom = ""
    elif gain_first:
        side = gain
        bottom = f'<section class="doc-block efn-faqs">{faq_box}</section>' if show_faqs else ""
    else:
        side = f'<div class="doc-photo{photo_cls}"><img src="../assets/img/{photo[0]}" alt="{photo[1]}" loading="lazy"></div>'
        bottom = f'<section class="doc-block efn-bottom">\n    {faq_box}\n    {gain}\n  </section>' if show_faqs else ""
    units_html = f"""<section id="content" class="doc-block doc-content">
    <p class="eyebrow doc-label">{content_label}</p>
    <h2>{len(units)} {units_word}, <span class="accent">{h2_units}</span></h2>
    <div class="units-x">
      <div class="unit-tabs left" role="tablist" aria-label="Course units">{left}</div>
      <div class="unit-stage"><span class="unit-blob" aria-hidden="true"></span>{panels}</div>
      <div class="unit-tabs right" role="tablist" aria-label="Course units, continued">{right}</div>
    </div>
  </section>"""
    related = [x for x in COURSES if x["cat"] == c["cat"] and x["slug"] != c["slug"]][:3]
    rel = "".join(edu_card(x, p) for x in related) + extra_rel
    body = f"""
<section class="course-hero efn-hero{'' if hero else ' no-photo'}{hero_cls}"{f" style=\"background-image:url('{p}assets/img/{hero}')\"" if hero else ''}><div class="wrap doc-wrap">
  <p class="crumbs"><a href="{p}education.html">Education and training</a> › <a href="{p}education.html#{crumb[0]}">{crumb[1]}</a></p>
  <p class="eyebrow">{eyebrow}</p>
  <h1>{h1 or f'Online English <span class="accent">for {who_for}.</span>'}</h1>
  <p class="lead">{e(lead)}</p>{hero_aside}
</div></section>
<div class="wrap doc-wrap kd-wrap">
  <div class="key-details" aria-label="Key details">
    <p class="kd-title">Key details</p>
    <dl class="kd-list">{details}</dl>
    <a class="btn btn-primary kd-btn" href="{apply}">Apply or enquire {ARROW}</a>
  </div>
</div>
<section class="block tint doc-section"><div class="wrap doc-wrap">
  {top_html}<section id="overview" class="doc-block doc-overview{'' if side else ' solo'}">
    <div>
      <p class="eyebrow doc-label">Course overview</p>
      <h2>{h2_overview}</h2>
      {overview_pre}{overview_html}
    </div>
    {side}
  </section>
  {before_html}{content_html or units_html}{after_html}
  {bottom}
</div></section>
<section class="block white"><div class="wrap">
  {section_head("Related programmes", "You may also ", "be interested in.")}
  <div class="ec-grid ec-grid-rel">{rel}</div>
</div></section>
"""
    page(f"courses/{c['slug']}.html", plain(c["title"]), c["short"] + " " + plain(c["who"]), body,
         active=f"courses/{c['slug']}.html")



def build_english_for_nurses(c):
    build_english_units_page(c, EFN_UNITS, EFN_OVERVIEW, "nurses-hero.jpg", "nurses", "B1–B2",
                             'English that keeps <span class="accent">patients safe.</span>', "admission to end-of-life care.",
                             photo=("nurses-online.webp", "A nurse giving a patient a vaccination"))


EFG_OVERVIEW = [
    "Communicating accurately and effectively is critical to the safety, care and wellbeing of patients.",
    "This 100-hour, online course teaches the English that enables GPs to deliver outstanding levels of practice and care, build strong relationships with patients and colleagues, and lead and participate in successful healthcare teams.",
    "The course is designed for GPs and medical students with an intermediate to advanced level of English.",
]
EFG_UNITS = [
    ("Consulting Patients", ["Greeting a patient", "Clerking a patient", "Non-verbal communication and therapeutic listening", "The patient admission form", "Writing a patient file note", "The body: anterior", "The body: posterior"]),
    ("Interviewing a Patient", ["The language used in healthcare", "Conducting patient interviews", "The Calgary–Cambridge Observation Guide", "Asking different types of questions", "Cardiovascular conditions"]),
    ("Examining a Patient", ["Patient confidentiality", "Putting a patient at ease", "The female reproductive system", "Doing an internal examination", "Protecting vulnerable patients", "The body: the senses", "The body: the mouth", "Writing letters to a family doctor or GP"]),
    ("Explaining Tests", ["Types of blood tests", "Taking a blood sample", "Radiological tests", "Testing for tuberculosis", "Cervical smear tests", "Taking a urine specimen", "Diabetes tests", "Pathology forms"]),
    ("Taking Observations", ["Blood pressure and pulse", "Temperature", "Discussing neurological changes", "The body: the arms", "The body: the hands", "The body: skin, nails, hair"]),
    ("Talking about Pain", ["Talking about pain", "Talking about pain severity", "Using pain scales", "Talking about pain location", "Describing acute and chronic pain", "Discussing chronic back pain"]),
    ("Discussing a Diagnosis", ["Discussing a diagnosis", "The body: the abdomen", "The body: the intestines", "Discussing IBS with a patient", "Infectious diseases and conditions", "The body: the ears"]),
    ("Falls and Injuries", ["Discussing injuries", "The body: bones and ligaments", "The body: muscles and tendons", "Managing a fractured clavicle 1", "Managing a fractured clavicle 2", "The body: shoulders", "Care of a patient with a plaster cast", "The body: feet and ankles", "The body: hips, thighs and pelvis, discussing arthritis"]),
    ("Administration of Medications", ["Administering medications", "Dose and frequency of medication", "Allergies and adverse drug reactions", "Talking about side effects and precautions", "Analgesia and side effects", "Patient controlled analgesia", "Medication and the elderly", "The body: the eyes", "Putting in eye ointment"]),
    ("Breathing Difficulties", ["Breathing equipment", "The body: the chest", "Talking about respiration", "Talking about breathing difficulties", "Upper respiratory tract infections", "Managing asthma", "Breathing in asthma", "Suggesting lifestyle changes"]),
    ("Explaining Treatment", ["Diabetes management", "Constipation", "Managing urinary incontinence", "Stoma therapy", "The kidneys, fluid loss and dehydration"]),
    ("Oncology and End-of-Life Care", ["Types of cancers", "Oncology and chemotherapy", "Radiotherapy", "The breast and breast cancer", "Cancer of the cervix", "Lung cancer", "Writing to the GP after treatment for lung cancer", "Discussing palliative care", "End-of-life care"]),
    ("Wound Management", ["Discussing different diagnoses", "Discussing injuries", "Discussing IBS", "Infectious diseases and conditions", "Answering a bleep", "The body: intestines, abdomen", "The body: feet, ankles"]),
]


EFR_OVERVIEW = [
    "The demand for radiography has grown dramatically over the last few years. Medical imaging plays a vital role in modern healthcare, with almost all patient pathways reliant on an effective service to improve patient outcomes.",
    "This 30-hour, online course teaches the English that enables radiographers to enhance their professional communication internationally.",
    "It teaches the language you need to participate effectively in this international world, whether it be treating patients in English or keeping up with new research and attending conferences.",
    "The course is designed for students with an upper-intermediate or advanced (B1 or B2) level of English.",
    "The course is dynamic and engaging. It includes video, audio, articles, vocabulary, recording and pronunciation activities.",
]
EFR_UNITS = [
    ("The Radiographer", ["The job", "The training and skills you need", "Safety in radiography", "Patient communication: a patient history"]),
    ("MRI", ["What is magnetic resonance imaging?", "The uses of MRI", "Future development in MRI", "MRI and patients"]),
    ("The Chest X-ray", ["The chest and ribs", "Respiration", "Diagnosing and monitoring", "Patient communication: instructing the patient"]),
    ("The CT Scan", ["The CT scanner", "Having a CT scan", "The contrast medium in CT", "The uses of CT", "CT or virtual colonoscopy", "Patient communication: CT scans"]),
    ("Communication in Radiography", ["Greeting the patient", "A communication framework in healthcare", "Communication style in radiography", "Communicating for special situations", "Communication with challenging patients"]),
]


def build_english_for_radiography(c):
    build_english_units_page(c, EFR_UNITS, EFR_OVERVIEW, "radiography-hero.jpg", "radiography", "B1–B2",
                             'English for <span class="accent">medical imaging.</span>', "patient history to CT scan.",
                             gain_first=True, show_faqs=False)

EFP_OVERVIEW = [
    "This 10-hour, online course is designed specifically for those who work in the healthcare industry and want to use English more proficiently at work, in research or in their studies.",
    "At the end of this course, you will have learnt the English you need to discuss pandemic terminology.",
    "The course is designed for students with an upper-intermediate or advanced (B1 or B2) level of English.",
    "The course is accredited and certificated by the CPD Standards Office in the UK, whose professional qualifications are recognised around the world.",
    "The course is dynamic and engaging. It includes video, audio, articles, vocabulary, recording and pronunciation activities.",
]
EFP_TOPICS = ["What are viruses?", "Types of virus", "Coronaviruses and Covid-19", "Management of pandemics", "Antivirals and vaccines"]
EFP_FORMATS = ["Vocabulary and pronunciation", "Animated videos", "Talks and discussions", "Articles", "Most up-to-date content"]


def build_english_for_pandemics(c):
    def deck(title, items, key):
        cards = "".join(f'<li class="efp-card" style="--i:{i - 2}"><span class="n">{i + 1:02d}</span><span class="t">{e(t)}</span></li>'
                        for i, t in enumerate(items))
        return (f'<div class="efp-deck" tabindex="0" role="group" aria-label="{e(title)}" aria-expanded="false" data-deck="{key}">'
                f'<ol class="efp-cards">{cards}</ol>'
                f'<div class="efp-cover"><p>{e(title)}</p></div></div>')
    content = f"""<section id="content" class="doc-block doc-content">
    <p class="eyebrow doc-label">Study units include</p>
    <h2>From viruses <span class="accent">to vaccines.</span></h2>
    <div class="efp-stage">
      {deck("What you'll study", EFP_TOPICS, "study")}
      {deck("How you'll learn", EFP_FORMATS, "learn")}
    </div>
  </section>"""
    build_english_units_page(c, [], EFP_OVERVIEW, "pandemics-hero.jpg", "pandemics", "B1–B2",
                             'English for <span class="accent">pandemics.</span>', "",
                             photo=("pandemics-virus.jpg", "A close-up illustration of a coronavirus"),
                             photo_cls=" framed", show_faqs=False, content_html=content)

MT_OVERVIEW = [
    "Medical terminology is language used to precisely describe the human body, including its different parts, processes, conditions affecting it, and treatments and procedures performed upon it.",
    "By using an agreed set of medical terms, healthcare professionals can communicate accurately with other professionals around the world.",
    "At first, medical terminology can seem like another language. However, it has a regular structure that can be learnt quickly. In essence, you need to understand the roots of medical terms, very often derived from Old English, Latin or Greek, and the prefixes and suffixes which combine with the roots to give specific meanings.",
    "You read, listen and do multiple activities to learn the many terms in the course. At the end of the course, you will receive an electronic certificate.",
]
MT_CONTENTS = ["Analysis of root words, prefixes and suffixes", "Terms for parts of the body and body systems",
               "Terms for conditions, treatments and procedures", "Pronunciation guide",
               "Translating medical terms into everyday language", "Using medical terms in practice"]
MT_WHO = ["Healthcare professionals and students", "Anyone thinking about a career in medical administration",
          "Anyone with an interest in discovering more about medical language, its etymology and meaning"]


_O = 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
MO_ICONS = [   # one per item in "included", same order
    f'<svg viewBox="0 0 24 24" {_O}><path d="M4 21V5a1 1 0 0 1 1-1h14a1 1 0 0 1 1 1v16M2 21h20M12 8v6M9 11h6M10 21v-3h4v3"/></svg>',
    f'<svg viewBox="0 0 24 24" {_O}><path d="M3 11l9-7 9 7M5 9.5V20h14V9.5M10 20v-5h4v5"/></svg>',
    f'<svg viewBox="0 0 24 24" {_O}><path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z"/><path d="M14 3v5h5M8.5 13h7M8.5 17h5"/></svg>',
    f'<svg viewBox="0 0 24 24" {_O}><rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="3"/><path d="M9 16h6"/></svg>',
    f'<svg viewBox="0 0 24 24" {_O}><path d="M3 16l1.5-5A2 2 0 0 1 6.4 9.5h11.2a2 2 0 0 1 1.9 1.5L21 16v3h-2.5M5.5 19H3v-3h18"/><circle cx="7.5" cy="19" r="1.8"/><circle cx="16.5" cy="19" r="1.8"/></svg>',
    f'<svg viewBox="0 0 24 24" {_O}><path d="M8 3h6l4 4v13a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><rect x="9.5" y="11" width="6" height="6" rx="1"/></svg>',
    f'<svg viewBox="0 0 24 24" {_O}><rect x="6" y="3" width="12" height="14" rx="3"/><path d="M6 11h12M9 21l1.5-4M15 21l-1.5-4"/><circle cx="9.5" cy="14" r=".6"/><circle cx="14.5" cy="14" r=".6"/></svg>',
    f'<svg viewBox="0 0 24 24" {_O}><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/></svg>',
]


def build_medical_observership(c):
    tick = '<span class="mo-check" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg></span>'
    items = "".join(f'<li>{tick}{e(t)}</li>' for t in c["included"])
    content = f"""<section id="content" class="doc-block doc-content mo-stage">
    <span class="mo-dots" aria-hidden="true"></span>
    <div class="mo-panel">
      <svg class="mo-shape mo-tri" viewBox="0 0 40 36" aria-hidden="true"><path d="M2 2h36L20 34z"/></svg>
      <span class="mo-shape mo-semi" aria-hidden="true"></span>
      <span class="mo-shape mo-circ" aria-hidden="true"></span>
      <span class="mo-shape mo-oval" aria-hidden="true"></span>
      <span class="mo-shape mo-plus" aria-hidden="true"></span>
      <div class="mo-panel-text">
        <p class="eyebrow doc-label">What's included</p>
        <h2>Everything arranged, <span class="accent">from arrival to certificate.</span></h2>
        <ul class="mo-list">{items}</ul>
      </div>
      <div class="mo-emblem" aria-hidden="true">
        <span class="mo-ring"></span>
        <div class="mo-disc">{MO_ICONS[0]}</div>
      </div>
    </div>
  </section>"""
    who = (f'<p class="oet-sub">Who it\'s for</p><p class="cm-who">{e(c["who"])}</p>'
           f'<p class="oet-sub">About the programme</p>')
    build_english_units_page(c, [], c["overview"], None, "", None,
                             'See UK healthcare <span class="accent">from the inside.</span>', "",
                             gain_first=True, content_html=content,
                             h1='Medical Observership <span class="accent">Programme.</span>', lead=c["short"],
                             eyebrow="Healthcare Training", crumb=("clinical", "Clinical experience"), overview_pre=who,
                             extra_rel=edu_card(_course("oet-preparation"), "../") + english_group_card("../"))


EC_UNITS = [
    ("Health assessment", ["Health assessment", "Vital signs taking"]),
    ("Hygiene and nutrition", ["Hygiene and personal care", "Perineal care", "Diet and nutrition care"]),
    ("Falls and wound care", ["Prevention of falls", "Pressure ulcer care", "Wound care"]),
    ("Oxygen and medication", ["Oxygen therapy administration", "Medication administration"]),
    ("Infection control", ["Food safety", "Infection control"]),
    ("Dementia, stroke and heart attack", ["Dementia care", "Stroke care", "Heart attack care"]),
    ("Emergency care", ["First aid", "CPR", "AED skills"]),
    ("Review and final examination", ["Course review", "Final examination"]),
]
_L = 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
# (label, title, one-line summary, full description, icon)
LD_MODULES = [
    ("Module one", "Technicalities of a leader", "Frameworks, strategy, vision and stakeholders.",
     "This module introduces different frameworks and styles for leading and managing. You learn critical skills for healthcare leadership, including developing strategic priorities, creating a vision for your initiatives, stakeholder mapping and action planning, and you come to understand the role of leaders and stakeholder engagement.",
     f'<svg viewBox="0 0 24 24" {_L}><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>'),
    ("Module two", "Building your leadership skills", "Your strengths, diversity and high-performing teams.",
     "Against a backdrop of an ageing population and advances in technology and healthcare, this module challenges you to define yourself and your qualities as a leader. You explore your strengths, how others perceive you, embracing diversity, and how to cultivate high performance at team and organisational levels.",
     f'<svg viewBox="0 0 24 24" {_L}><circle cx="12" cy="7.5" r="3.5"/><path d="M5 20a7 7 0 0 1 14 0"/></svg>'),
    ("Module three", "Decision making and management styles", "Leading change and measuring its impact.",
     "This module focuses on applying organisational change in complex healthcare settings with many stakeholders. You examine the theory of leading and managing change, and learn how to design a change management strategy, including how to measure outcomes and impact meaningfully.",
     f'<svg viewBox="0 0 24 24" {_L}><path d="M20 12a8 8 0 0 1-14 5.3M4 12a8 8 0 0 1 14-5.3"/><path d="M18 3v4h-4M6 21v-4h4"/></svg>'),
]
LD_UCL = [
    "UCL is an established world top 10 university and a global leader in research and enterprise across medicine, health and education, making it the ideal home for the world's first business school dedicated to health.",
    "Health spans all of UCL's faculties, with half of the university's staff working in areas of global health and human wellbeing.",
    "UCL research is at the forefront of improving health and healthcare through exceptional leadership and strategic innovation.",
]


def build_leadership(c):
    mods = "".join(f"""<article class="ld-mod">
      <p class="ld-mod-n">{e(n)}</p>
      <h3>{e(t)}</h3>
      <p class="ld-mod-sum">{e(sm)}</p>
      <details class="ld-more-t" name="ld-modules"><summary><span>Read more</span></summary><p>{e(d)}</p></details>
    </article>""" for n, t, sm, d, ic in LD_MODULES)
    ucl = "".join(f"<p>{e(t)}</p>" for t in LD_UCL)
    faqs = "".join(f'<details class="cm-faq" name="faq-{c["slug"]}"><summary>{e(q)}<span class="plus" aria-hidden="true"></span></summary><p>{a}</p></details>'
                   for q, a in c["faqs"])
    content = f"""<section id="content" class="doc-block doc-content">
    <p class="eyebrow doc-label">Course structure</p>
    <h2>Three modules, <span class="accent">eight weeks.</span></h2>
    <div class="ld-mods">{mods}</div>
  </section>
  <section class="doc-block ld-bottom">
    <div class="ld-ucl-col">
      <!-- From Uiverse.io by Uncannypotato69 - https://uiverse.io/Uncannypotato69/angry-rattlesnake-53
           MIT License, Copyright (c) Uncannypotato69 -->
      <div class="ld-ucl-card ld-ucl-stone">
        <h3>About UCL Global Business School for Health</h3>
        <p class="ld-ucl-sub">World top 10 university</p>
        <details class="ld-more-t"><summary><span>More info</span></summary>{ucl}</details>
      </div>
    </div>
    <div class="cm-faqs faq-x">
      <p class="eyebrow doc-label">Frequently asked questions</p>
      {faqs}
    </div>
  </section>"""
    who = (f'<p class="oet-sub">Who it\'s for</p><p class="cm-who">{e(c["who"])}</p>'
           f'<p class="oet-sub">About the course</p>')
    build_english_units_page(c, [], c["overview"], "leadership-hero.jpg", "", "Certificate of participation",
                             'Prepare for <span class="accent">future leadership roles.</span>', "",
                             gain_first=True, show_faqs=False, level_label="Certificate", content_html=content,
                             h1='Leadership in <span class="accent">healthcare.</span>',
                             lead="An 8-week online course with UCL Global Business School for Health, for healthcare professionals preparing to lead.",
                             eyebrow="Healthcare Training", crumb=("professional", "Professional development"),
                             overview_pre=who)


CAMP_THEMES = [
    ("UK healthcare and careers", ["The NHS and the General Medical Council (GMC)", "UK medical training pathways", "Human factors: communication and leadership in paediatrics"]),
    ("Foundations of paediatrics", ["Common paediatric conditions and infections", "Children's vital signs: normal and abnormal", "Growth and development", "Developmental assessment tools and red flags"]),
    ("Paediatric cardiology", ["Introduction to paediatric cardiology", "Simulation: heart sounds, ECG basics and murmurs", "MDT case discussion"]),
    ("Clinical skills", ["Core paediatric clinical skills at the University of Liverpool", "Skills lab simulation with guided feedback", "Clinical shadowing on the wards"]),
    ("Children and families", ["Communicating with young children and families", "MDT meeting: child protection and psychosocial care"]),
    ("Emergency medicine and trauma", ["Principles of acute care", "Recognising the sick child", "Simulation: paediatric assessment and trauma scenarios"]),
    ("The future of medicine", ["Innovation, digital health and AI in medicine", "Group discussion: the future of clinical practice", "Student presentations: a clinical case or innovation idea", "Reflection, feedback and certificate ceremony"]),
]
CAMP_ALDER = [
    "Founded in 1914, Alder Hey Children's Hospital NHS Foundation Trust in Liverpool is one of the largest children's hospitals in the world. It cares for newborns, children and young people, from routine treatment to complex surgery, paediatric cardiology, neurosurgery, oncology and intensive care.",
    "The hospital has an outstanding reputation for clinical research and education, including early diagnosis of childhood disease, gene therapy, organ transplantation and innovative treatments. It works with leading universities and research institutions in the UK and abroad, and offers training for doctors, nurses and researchers.",
]
CAMP_RANKS = [("1st", "in the UK", "Paediatric emergency care"), ("2nd", "in the UK", "Paediatrics"), ("17th", "in the world", "Paediatrics")]
CAMP_SPECIALTIES = [
    ("Paediatric cardiology", "Internationally recognised care for congenital and acquired heart disease, including complex heart surgery and interventional treatment."),
    ("Paediatric emergency medicine", "One of the leading children's emergency departments in the UK and Europe, experienced in high-risk, complex and rare emergencies."),
    ("Paediatric oncology", "A modern children's cancer centre offering chemotherapy, radiotherapy, surgery and targeted therapy, with strengths in clinical trials."),
    ("Intensive and neonatal care", "A specialist neonatal unit caring for premature and low-birth-weight babies, with family-centred care."),
    ("Surgery and plastic surgery", "Complex paediatric surgery, including congenital repair, minimally invasive surgery and reconstruction."),
]


def build_medical_student_camp(c):
    ranks = "".join(f'<li><span class="sc-aw-n">{n}</span><span class="sc-aw-w">{w}</span><span class="sc-aw-t">{e(t)}</span></li>'
                    for n, w, t in CAMP_RANKS)
    specs = "".join(f'<li><h4>{e(t)}</h4><p>{e(d)}</p></li>' for t, d in CAMP_SPECIALTIES)
    before = f"""<section class="doc-block sc-sites">
    <p class="eyebrow doc-label">Two locations</p>
    <h2>Choose London <span class="accent">or Liverpool.</span></h2>
    <!-- Card effect from Uiverse.io by Smit-Prajapati - https://uiverse.io/Smit-Prajapati/spicy-rat-83
         MIT License, Copyright (c) Smit-Prajapati (Smit Prajapati) -->
    <div class="sc-site-grid">
      <article class="sc-uv" tabindex="0">
        <span class="sc-uv-border" aria-hidden="true"></span>
        <div class="sc-uv-content">
          <h3 class="sc-uv-city"><span class="sc-uv-word">London</span><span class="sc-uv-trail" aria-hidden="true"></span></h3>
          <p class="sc-uv-name">UK China Medical Student Study Camp</p>
          <p class="sc-uv-hint" aria-hidden="true"><span>Read more</span><svg viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M1 1.5l5 5 5-5"/></svg></p>
          <p class="sc-uv-desc">Medical English terminology teaching and clinical diagnostic training inside a London medical centre, where students observe real doctor–patient consultations.</p>
        </div>
        <span class="sc-uv-bottom" aria-hidden="true">Summer and winter camps</span>
      </article>
      <article class="sc-uv sc-uv-alt" tabindex="0">
        <span class="sc-uv-border" aria-hidden="true"></span>
        <div class="sc-uv-content">
          <h3 class="sc-uv-city"><span class="sc-uv-word">Liverpool</span><span class="sc-uv-trail" aria-hidden="true"></span></h3>
          <p class="sc-uv-name">Alder Hey Hospital Camp</p>
          <p class="sc-uv-hint" aria-hidden="true"><span>Read more</span><svg viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M1 1.5l5 5 5-5"/></svg></p>
          <p class="sc-uv-desc">Two weeks of paediatric clinical teaching, simulation and ward shadowing at Alder Hey Children's Hospital, with a certificate of participation from the University of Liverpool.</p>
        </div>
        <span class="sc-uv-bottom" aria-hidden="true">Summer and winter camps</span>
      </article>
    </div>
  </section>"""

    top = f"""  <section class="doc-block sc-alder">
    <p class="eyebrow doc-label">Liverpool camp</p>
    <h2>Alder Hey <span class="accent">Children's Hospital.</span></h2>
    <div class="sc-uol">
      <img src="../assets/img/uol-logo-white.png" width="720" height="205" alt="University of Liverpool" loading="lazy">
      <div class="sc-uol-text">
        <p class="sc-uol-k">Certificate of participation</p>
        <p>Students on the Liverpool camp receive a certificate of participation issued by the University of Liverpool.</p>
      </div>
    </div>
    <div class="sc-alder-top">
      <div class="sc-photos">
        <figure class="sc-photo sc-photo-a"><img src="../assets/img/alder-hey-entrance.jpg" alt="The main entrance of Alder Hey Children's Hospital in Liverpool" loading="lazy"></figure>
        <figure class="sc-photo sc-photo-b"><img src="../assets/img/alder-hey-emergency.jpg" alt="Alder Hey Children's Emergency department building" loading="lazy"></figure>
      </div>
      <!-- Card effect from Uiverse.io by Javierrocadev - https://uiverse.io/Javierrocadev/angry-dolphin-32
           MIT License, Copyright (c) Javierrocadev (Javier Roca), Javierrocadev (Javier Roca) -->
      <div class="sc-award">
        <span class="sc-aw-deco" aria-hidden="true">
          <span class="aw-ring"></span><span class="aw-dot"></span><span class="aw-grid"></span>
          <svg class="aw-squig" viewBox="0 0 120 24"><path d="M2 12c10-10 20-10 29 0s19 10 29 0 19-10 29 0 19 10 29 0"/></svg>
          <svg class="aw-star" viewBox="0 0 24 24"><path d="M12 2l2.6 6.9L22 9.3l-5.8 4.6L18.2 21 12 17l-6.2 4 2-7.1L2 9.3l7.4-.4z"/></svg>
          <svg class="aw-tri" viewBox="0 0 40 36"><path d="M20 3l17 30H3z"/></svg>
        </span>
        <ul class="sc-aw-box" aria-label="Rankings">{ranks}</ul>
        <div class="sc-aw-text">
          <h3>About Alder Hey Children's Hospital</h3>
          <p class="sc-aw-sub">One of the largest children's hospitals in the world</p>
          <details class="sc-aw-more"><summary><span>More info</span></summary>{"".join(f"<p>{e(t)}</p>" for t in CAMP_ALDER)}</details>
        </div>
      </div>
    </div>
    <p class="sc-spec-k">Specialty strengths</p>
    <ul class="sc-specs">{specs}</ul>
  </section>"""
    who = (f'<p class="oet-sub">Who it\'s for</p><p class="cm-who">{e(c["who"])}</p>'
           f'<p class="oet-sub">About the camp</p>')
    build_english_units_page(c, CAMP_THEMES, c["overview"], None, "", "University of Liverpool (Liverpool camp)",
                             'Learn medicine <span class="accent">inside the NHS.</span>',
                             "from the NHS to the future of medicine.",
                             gain_first=True,
                             h1='Medical Student <span class="accent">Study Camp.</span>', lead=c["short"],
                             eyebrow="Healthcare Training", crumb=("clinical", "Clinical experience"),
                             overview_pre=who, units_word="themes", content_label="What you'll study",
                             before_html=before, top_html=top, level_label="Certificate")


def build_elderly_care(c):
    who = (f'<p class="oet-sub">Who it\'s for</p><p class="cm-who">{e(c["who"])}</p>'
           f'<p class="oet-sub">About the course</p>')
    build_english_units_page(c, EC_UNITS, c["overview"], "elderly-care-hero.jpg", "", "City &amp; Guilds",
                             'Skilled, compassionate <span class="accent">care for older people.</span>',
                             "taught live by registered nurses.",
                             gain_first=True, level_label="Certificate",
                             h1='Online Elderly Care <span class="accent">training.</span>', lead="An 8-week online course, taught live by registered nurses, in the safe and effective care of older people.",
                             eyebrow="Healthcare Training", crumb=("professional", "Professional development"),
                             overview_pre=who, units_word="lessons")


# A hand-drawn style tick box: a slightly uneven square, pencil hatching and a tick
SKETCH_TICK = ('<span class="sk-check" aria-hidden="true"><svg viewBox="0 0 28 28" fill="none" stroke-linecap="round" stroke-linejoin="round">'
               '<path class="sk-hatch" d="M6.5 13.5l7-7M6.5 18.5l12-12M8 22l14-14M13 22.5l9.5-9.5"/>'
               '<path class="sk-box" d="M4.6 5.3c4.6-.7 13.4-1 19-.4.4 5.2.5 12.1-.2 18.3-6.4.6-13.4.4-18.6.1-.5-6.2-.6-13.1-.2-18z"/>'
               '<path class="sk-tick" d="M7.8 14.6l4.4 4.6 9.6-12"/></svg></span>')
MT_EMBLEM = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
             '<path d="M2 5.5c3-1.2 6.5-1.2 10 1v13c-3.5-2.2-7-2.2-10-1z"/><path d="M22 5.5c-3-1.2-6.5-1.2-10 1v13c3.5-2.2 7-2.2 10-1z"/>'
             '<path d="M5 10h4M5 13h3M15 10h4M15 13h3"/></svg>')


def build_medical_terminology(c):
    items = "".join(f'<li>{SKETCH_TICK}{e(t)}</li>' for t in MT_CONTENTS)
    content = f"""<section id="content" class="doc-block doc-content mo-stage mt-stage">
    <span class="mo-dots" aria-hidden="true"></span>
    <div class="mo-panel">
      <svg class="mo-shape mo-tri" viewBox="0 0 40 36" aria-hidden="true"><path d="M2 2h36L20 34z"/></svg>
      <span class="mo-shape mo-semi" aria-hidden="true"></span>
      <span class="mo-shape mo-circ" aria-hidden="true"></span>
      <span class="mo-shape mo-oval" aria-hidden="true"></span>
      <span class="mo-shape mo-plus" aria-hidden="true"></span>
      <div class="mo-panel-text">
        <p class="eyebrow doc-label">What's in the course</p>
        <h2>From root words <span class="accent">to real practice.</span></h2>
        <ul class="mo-list mt-list">{items}</ul>
      </div>
      <div class="mo-emblem" aria-hidden="true">
        <span class="mo-ring"></span>
        <div class="mo-disc">{MT_EMBLEM}</div>
      </div>
    </div>
  </section>"""
    who = ('<p class="oet-sub">Who it\'s for</p><ul class="mt-who">'
           + "".join(f"<li>{e(t)}</li>" for t in MT_WHO) + '</ul><p class="oet-sub">About the course</p>')
    build_english_units_page(c, [], MT_OVERVIEW, "terminology-hero.jpg", "medical terminology", "Electronic certificate",
                             'The language of <span class="accent">medicine.</span>', "",
                             gain_first=True, show_faqs=False, content_html=content, level_label="Certificate",
                             overview_pre=who)

MAW_OVERVIEW = [
    "This course enables medical professionals and students to engage internationally.",
    "Writing articles, giving presentations, listening to lectures and reading research papers in English is increasingly important in the globalised world of healthcare.",
    "LME’s online English for Medical Academic Purposes course gives you the language skills you need to study and work effectively with English language materials at a high level.",
    "It provides the tools you need to write effectively, attend international conferences and events, and work with professionals and students from other countries.",
    "English is the lingua franca of international medicine and pharmacy. The vast majority of research is published in English, and most conferences are given in English.",
]
# (label, statement, icon) for the six cards
_I = 'fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'
MAW_ENABLES = [
    ("Research", "Keep up with the latest research",
     f'<svg viewBox="0 0 100 100" {_I}><circle cx="42" cy="42" r="26"/><path d="M61 61l25 25"/></svg>'),
    ("Conferences", "Attend and speak at conferences",
     f'<svg viewBox="0 0 100 100" {_I}><rect x="36" y="10" width="28" height="48" rx="14"/><path d="M24 46a26 26 0 0 0 52 0M50 72v18M34 90h32"/></svg>'),
    ("Writing", "Write articles and reports in English",
     f'<svg viewBox="0 0 100 100" {_I}><path d="M66 12l22 22-50 50H16V62z"/><path d="M56 22l22 22"/></svg>'),
    ("Overseas", "Study and practise overseas",
     f'<svg viewBox="0 0 100 100" {_I}><circle cx="50" cy="50" r="38"/><path d="M12 50h76M50 12c-14 16-14 60 0 76M50 12c14 16 14 60 0 76"/></svg>'),
    ("Projects", "Participate in international projects",
     f'<svg viewBox="0 0 100 100" {_I}><rect x="12" y="12" width="32" height="32" rx="8"/><rect x="56" y="12" width="32" height="32" rx="8"/><rect x="12" y="56" width="32" height="32" rx="8"/><rect x="56" y="56" width="32" height="32" rx="16"/></svg>'),
    ("Networking", "Network effectively in the global healthcare environment",
     f'<svg viewBox="0 0 100 100" {_I}><circle cx="50" cy="22" r="10"/><circle cx="20" cy="76" r="10"/><circle cx="80" cy="76" r="10"/><path d="M45 31L25 67M55 31l20 36M30 76h40"/></svg>'),
]


def build_medical_academic_writing(c):
    items = "".join(f'<li class="maw-card"><span class="maw-icon" aria-hidden="true">{svg}</span>'
                    f'<p class="maw-label">{e(lab)}</p><p class="maw-text">{e(t)}</p></li>'
                    for lab, t, svg in MAW_ENABLES)
    content = f"""<section id="content" class="doc-block doc-content">
    <p class="eyebrow doc-label">Why medical academic English</p>
    <h2>A strong command of academic English <span class="accent">lets you:</span></h2>
    <ul class="maw-grid">{items}</ul>
  </section>"""
    build_english_units_page(c, [], MAW_OVERVIEW, "academic-writing-hero.jpg", "medical academic writing", None,
                             'English for <span class="accent">academic medicine.</span>', "",
                             gain_first=True, show_faqs=False, content_html=content)

WFP_OVERVIEW = [
    "This 30-hour course is for healthcare researchers, professionals and students who want to write research articles in English for submission to international journals.",
    "It teaches the structure and language needed, describes the conventions used, analyses multiple examples, and provides tasks to complete. By the end of the course, you will have a clear idea of what you need to do to have your research successfully published.",
    "The course is written by John Skelton BA MA FRCGP (Hon), Emeritus Professor at the Institute of Clinical Science at the University of Birmingham. He is the author of two books on clinical communication, and has had original research published in journals as diverse as Applied Linguistics, The Lancet and The British Medical Journal. In 2016 he became one of the few non-clinicians ever to be awarded Honorary Fellowship of the Royal College of General Practitioners.",
]
WFP_UNITS = [
    ("Introduction", ["Key challenges faced when writing research in English", "The IMRAD convention (Introduction, Methods, Results and Discussion)", "Using a strong, predictable structure when writing"]),
    ("The Game of Writing", ["How readers read", "Understanding the rules for writing for publication"]),
    ("Writing the Introduction", ["Structuring an Introduction", "A key framework to use: the ‘four moves’", "Analysing examples and language", "Writing a ‘framework version’"]),
    ("Writing the Methods", ["The CONSORT statement", "The Methods checklist", "Analysing examples and language"]),
    ("Writing the Results", ["The ideal vs the real", "The Results checklist", "Using tables", "Analysing examples and language"]),
    ("Writing the Discussion", ["How to structure the Discussion", "Articulating findings, explanations and implications", "Describing strengths and limitations", "Analysing examples and language"]),
    ("Do Too Many Cooks Spoil the Broth?", ["Using the IMRAD checklist to structure a research article", "Developing an example research article", "Writing an example research article"]),
    ("A Note on Qualitative Research", ["Qualitative vs quantitative research", "Features of qualitative research", "Analysing examples and language"]),
    ("10 Tips for Submission", ["Abstract", "Journal selection", "References", "Covering letter", "Engaging with editors", "Review and revision"]),
    ("Collecting Examples", ["Identifying common language patterns", "Collecting examples of useful language"]),
]


def build_writing_for_publication(c):
    build_english_units_page(c, WFP_UNITS, WFP_OVERVIEW, "publication-hero.png", "writing for publication", None,
                             'Get your research <span class="accent">published.</span>', "from first draft to submission.",
                             gain_first=True, show_faqs=False, h1='Writing <span class="accent">for publication.</span>')

IELTS_OVERVIEW = [
    "If you need a high score in IELTS for study or professional reasons, then this course will help you.",
    "This online course has 50 hours of teaching content. It teaches you the language, the techniques and the strategies you need to maximise your score.",
    "You will also have two complete practice IELTS tests, timed so you see how you will perform in the actual test.",
]
IELTS_TUTOR = ["Work directly with an IELTS expert", "Zoom video teaching sessions for detailed input and practice",
               "Detailed marking and feedback on four pieces of IELTS Writing work within the course"]
IELTS_ONLINE = ["Accessible wherever you have an internet connection", "Engaging and motivating multimedia content",
                "Video tutorials, interactive questions, instant feedback and explanations",
                "Trackable, so you can easily check your progress and scores",
                "Updateable content, so it is always fresh and relevant"]


def build_ielts_preparation(c):
    online = "".join(f"<li>{e(t)}</li>" for t in IELTS_ONLINE)
    tutor = "".join(f"<li>{e(t)}</li>" for t in IELTS_TUTOR)
    content = f"""<section id="content" class="doc-block doc-content">
    <p class="eyebrow doc-label">Course options</p>
    <h2>Study on your own, <span class="accent">or with a tutor.</span></h2>
    <div class="io-wrap">
      <article class="io-card io-self">
        <span class="io-blob" aria-hidden="true"></span>
        <p class="io-kicker">Self-study</p>
        <h3>Online Academic IELTS Course</h3>
        <p class="io-sub">50 hours of teaching content, at your own pace.</p>
        <p class="io-list-title">Why online</p>
        <ul class="io-feats">{online}</ul>
      </article>
      <article class="io-card io-tutor">
        <span class="io-sticker">Advanced option</span>
        <p class="io-kicker">Course + Tutor</p>
        <h3>Online Academic IELTS Course + Tutor</h3>
        <p class="io-sub">Combine self-study with one-to-one IELTS lessons to maximise your chances of success. Get detailed feedback and advice on your Speaking and Writing, and answers to your questions on how to improve your score in all four test papers.</p>
        <ul class="io-feats">{tutor}</ul>
      </article>
    </div>
  </section>
  <section class="doc-block ielts-writer">
    <ul class="people">
      <li><div class="person"><div class="person-photo ielts-writer-photo"><img src="../assets/img/ielts-writer.jpg" alt="Annelie Phillips" loading="lazy"></div>
      <div class="person-card"><h3>Annelie Phillips</h3><p>IELTS trainer, materials writer and examiner</p></div></div></li>
    </ul>
    <div>
      <p class="eyebrow doc-label">About the writer</p>
      <h2>Written by <span class="accent">an IELTS examiner.</span></h2>
      <p class="doc-lead">Ms Annelie Phillips is a highly experienced IELTS trainer, materials writer and examiner. Having successfully prepared hundreds of learners to achieve high scores in the IELTS Academic test, Annelie understands exactly what candidates need to do to perform at their best in the test.</p>
      <p class="oet-sub">Tutor qualifications</p>
      <p>All tutors follow the British Council accreditation requirements, and all teachers have a minimum qualification of CELTA or equivalent (e.g. Trinity TESOL) and an initial degree.</p>
      <p>The majority of the tutors also hold a Diploma-level qualification, such as DELTA, and/or a Masters-level qualification or a PGCE in Modern Foreign Languages, described as TEFLQ by the British Council.</p>
    </div>
  </section>"""
    build_english_units_page(c, [], IELTS_OVERVIEW, "ielts-hero.jpg", "IELTS", "Score 5.5 to 6.5",
                             'Maximise your <span class="accent">IELTS score.</span>', "",
                             gain_first=True, show_faqs=False, content_html=content, level_label="Target score",
                             h1='Online Academic <span class="accent">IELTS preparation.</span>',
                             lead="Helping students achieve a score of 5.5 to 6.5 in the IELTS Academic English test.",
                             hero_cls=" ielts-hero")


ELC_OVERVIEW = [
    "Welcome to your Online English Evaluation.",
    "This test will give you an indication of your current level of English, and how it maps against the Common European Framework of Reference (CEFR), used around the world to describe language ability.",
    "It should take around 20 minutes to answer 60 multiple-choice questions. For each question, choose the best word or phrase (a, b, c or d) to fill the blank.",
    "When you have finished, you will receive an email with your results.",
]
# (level, name, sub-levels, colour class) for the CEFR staircase
ELC_LEVELS = [("A1", "Beginners", "1 and 2", "a1"), ("A2", "Basic level", "1 and 2", "a2"),
              ("B1", "Intermediate level", "1, 2, 3 and 4", "b1"), ("B2", "Upper-intermediate level", "1, 2, 3 and 4", "b2"),
              ("C1", "Advanced level", "", "c1")]


def build_english_level_check(c):
    side = ""
    steps = "".join(f'<li class="elc-step elc-{k}" style="--i:{i}"><div class="elc-badge"><b>{lv}</b><span>{e(nm)}</span>'
                    f'{f"<small>{e(sub)}</small>" if sub else ""}</div><div class="elc-riser" aria-hidden="true"></div></li>'
                    for i, (lv, nm, sub, k) in enumerate(ELC_LEVELS))
    content = f"""<section id="content" class="doc-block doc-content">
    <p class="eyebrow doc-label">Understanding your score</p>
    <h2>Where you sit on <span class="accent">the CEFR scale.</span></h2>
    <div class="elc-scale">
      <ol class="elc-steps">{steps}</ol>
      <div class="elc-bands" aria-hidden="true"><span class="elc-band-basic">Basic level</span><span class="elc-band-int">Intermediate level</span><span class="elc-band-adv">Advanced level</span></div>
    </div>
  </section>"""
    build_english_units_page(c, [], ELC_OVERVIEW, "level-check-hero.jpg", "level check", "60 multiple choice",
                             'Find your <span class="accent">level of English.</span>', "",
                             show_faqs=False, content_html=content, level_label="Questions",
                             h1='Online English <span class="accent">level check.</span>',
                             lead="Find out your current level of English so you can choose the right course.",
                             side_html=side, hero_cls=" elc-hero")

def build_english_for_gps(c):
    build_english_units_page(c, EFG_UNITS, EFG_OVERVIEW, "gp-hero.jpg", "GPs", "Intermediate to advanced",
                             'English for <span class="accent">primary care.</span>', "consultation to care plan.",
                             gain_first=True)


# OET preparation: summarised from the three LME brochures (assets/docs/oet-level-1/2/3.pdf).
OET_INTRO = [
    "OET is a globally recognised medical English exam which allows non-English speaking nurses to apply "
    "for nurse licences in English speaking countries and/or work inside private English-speaking hospitals. "
    "OET is preferred by nurses worldwide with its specific use of medical terminology compared to other English exams.",
    "OET has test centres globally. Your OET course will be taught in English by a highly qualified OET teacher "
    "from the United Kingdom. The course will be delivered over Zoom at a convenient time outside normal working hours.",
]
OET_FEATURES = [
    "20-week study programme",
    "Delivered online and available worldwide",
    "60 hours’ live teaching with an OET specialist",
    "2 dynamic, interactive lessons a week",
    "100 hours’ self-study, available on mobile and PC",
    "Targeted homework and assignments",
    "Small classes (12 to 20 students)",
]
OET_SCORES = [("0–9", "Beginner", "A1"), ("10–19", "Elementary", "A1+ to A2"),
              ("20–29", "Pre-intermediate", "A2+ to B1"), ("30–39", "Intermediate", "B1"),
              ("40–49", "Upper-intermediate", "B2"), ("50–60", "Advanced", "C1")]
OET_LEVELS = [
    dict(n=1, entry="CSE 4 / IELTS 4 / B1",
         desc="Level 1 is for those who can already understand and communicate in simple sentences in familiar situations, such as travel, work and family.",
         points=["Learn nursing language skills, including communicating with patients and colleagues, medical terms, and hospital-specific language.",
                 "Build your vocabulary, grammar and pronunciation.",
                 "Develop your healthcare listening, reading, writing and speaking skills.",
                 "Become familiar with the OET test and how to prepare for it."],
         extra=["Prepares for advancement to Level 2 & Level 3 courses"],
         weeks=[
             ["Introducing yourself and welcoming a patient", "Checking patient information, patient admission form", "Patient confidentiality", "People and places in a hospital, safety briefs", "Managing a visitor in a care home"],
             ["Taking patient observations, completing observations charts – blood pressure, pulse, EWS", "Using the present simple in healthcare", "Using the present continuous in healthcare", "OET Nursing – introduction and overview", "Language review"],
             ["Medical terminology", "Talking about meals", "ADLs: helping with mealtimes", "Completing a fluid balance chart", "Preventing dehydration"],
             ["Height, weight, malnutrition, MUST charts", "Using articles correctly", "Giving instructions, using imperatives in healthcare", "OET Listening – format, task types, how to prepare", "Language review"],
             ["Talking about incontinence", "Urine output, doing a urine dip", "Assisting patients with toileting, ostomies", "Talking about constipation", "Bowel charts, laxatives"],
             ["Types of medication", "Describing how things are shared and divided", "Describing quantities and amounts", "OET Listening – building study skills", "Language review"],
             ["Mobilising elderly patients", "Rehabilitation after injury", "Fractures, taking care of a plaster cast", "Mobility aids, helping a patient after a hip operation", "Patient handling, equipment, completing a patient handling plan"],
             ["Using adverbs of frequency", "Using the present perfect in healthcare 1", "Using the present perfect in healthcare 2", "OET Reading – format, task types, how to prepare", "Language review"],
             ["Pressure ulcers", "Managing pressure ulcers", "Log rolling a patient", "Using adjectives effectively", "Using comparatives and superlatives in healthcare"],
             ["Intentional rounding", "Pressure ulcer assessment tools, Waterlow chart", "Using the past simple in healthcare", "OET Reading – building study skills", "Language review"],
             ["Talking about falls, slips and trips", "Types of injuries and treatments", "Wounds and dressings", "Using enough, too, so, such in healthcare"],
             ["Dealing with a patient who has had a fall", "Falls prevention, completing a risk assessment chart", "Using the past continuous in healthcare", "How to approach OET Writing", "Language review"],
             ["Gerontology and ageing, associated legal and ethical issues", "Dementia in the elderly", "Parkinson’s disease", "Giving advice and making suggestions", "Making offers and requests"],
             ["Talking about osteoporosis", "End of life care provision", "Describing ability and possibility", "OET Writing – letter types", "Language review"],
             ["Infection cycle and contagious diseases", "Body temperature, taking a patient’s temperature", "Chest infections", "Talking about the future in healthcare – be going to", "Talking about the future in healthcare – future simple (will)"],
             ["Hospital acquired infections and their prevention", "MRSA, MRSA swabs", "Describing necessity and obligation", "OET Speaking role plays – all you need to know"],
             ["Types of pain, discussing pain", "Pain behaviours, pain scales", "Asking about pain", "Asking questions in healthcare 1", "Asking questions in healthcare 2"],
             ["Offering pain relief", "Chest pain, angina and cardiac arrest", "Chronic pain, giving a handover", "OET Speaking – essential language to learn", "Language review"],
             ["Talking about mental health", "Discussing depression", "Confusion in the elderly", "Using the past perfect in healthcare", "Using reflexive pronouns in healthcare"],
             ["Drug and alcohol misuse", "Dealing with challenging behaviour", "Prepositions of location and movement", "Language review", "End-of-course review"],
         ]),
    dict(n=2, entry="CSE 5/6 / IELTS 5.5 / Mid B2",
         desc="Level 2 is for those who can understand and communicate reasonably well in most common situations in work and life. You can describe experiences, events and hopes, and can explain your opinions and plans.",
         points=["Develop your clinical communication skills, medical terminology, and healthcare-specific language.",
                 "Consolidate and extend your healthcare-related vocabulary, grammar and pronunciation.",
                 "Further develop your healthcare listening, reading, writing and speaking skills.",
                 "Familiarise yourself further with the OET test and how to prepare for it."],
         extra=["Prepares for advancement to Level 3 courses"],
         weeks=[
             ["Staff in the hospital", "Working on a ward", "Introducing yourself to a patient", "Introducing yourself to a colleague", "Patient admission form"],
             ["Medical terminology review", "Prefixes and suffixes in diseases and conditions", "How to prepare for OET", "OET – the 12 professions", "Language review"],
             ["Types of pain", "The body: anterior & posterior", "Pain scales, back pain, handovers", "Painkillers and side effects", "Using PCA (patient-controlled analgesia)", "Talking about experiences – present perfect and past simple"],
             ["Osteoarthritis", "Asking about pain location", "Using state and dynamic verbs in the present", "OET Listening A, B, C – formats and question types", "Language review"],
             ["Pressure ulcers", "The body: lower back", "Changing a patient’s position", "Pressure area care of wheelchair bound patient, pressure area risk assessment", "Using the passive 1"],
             ["What are viruses, types of viruses", "Coronaviruses and Covid-19", "Using the passive 2", "OET Listening skills – predicting, signposting, managing time", "Language review"],
             ["Falls and injuries", "The body: hips, thighs, legs, foot", "Managing a fractured clavicle", "Sprains, strains, fractures and dislocations", "Care of a patient with a plaster cast"],
             ["Reporting an incident: slip on a wet floor", "Falls risk assessment, mobility aids", "Using the zero and first conditional", "OET Reading A, B, C – formats and question types", "Language review"],
             ["Infection control, inc PPE, HCAIs", "The body: skin, hair, nails", "Isolation nursing", "Taking a blood sample and blood pressure", "Using the second conditional"],
             ["Thermometers and taking temperature", "Describing wound infections", "Wound infections, wound care charts", "OET Reading skills – understanding attitude and opinion", "Language review"],
             ["Intravenous fluids", "The body: arm and hand", "Checking IV fluids and putting up IV fluids", "Charts: VIP scores, IV prescription; calculating IV fluids: pumps, flow rate, drip rate", "Fluid balance charts"],
             ["Preparing an IV injection", "Medication calculations: intravenous injections", "Using mixed conditionals in the present", "OET Writing skills – expanding case notes", "Language review"],
             ["Dose and frequency of medication", "Talking about side effects and precautions, TTAs", "The body: eye and ear", "Giving discharge advice about eye drops, putting in eye ointment", "Using conditionals in the past"],
             ["Medication and the elderly", "Drug charts", "Present perfect simple vs continuous", "OET Writing skills – organisation and layout", "Language review"],
             ["Breathing equipment", "The body: the chest", "Talking about lifestyle changes after pneumonia", "Talking about respiration and breathing difficulties", "Talking about the past – review and extension"],
             ["Upper respiratory tract infections", "Breathing in asthma, oxygen devices and prescription", "Past perfect simple vs continuous", "How to approach OET Speaking", "Language review"],
             ["Post-operative care", "The body: the abdomen", "Checking a patient after an operation", "Using SBAR", "Managing patient enquiries, managing a phone enquiry"],
             ["Explaining discharge care", "Community nurse referrals", "Talking about the future – review and extension", "OET Speaking skills – how to use the role card", "Language review"],
             ["Cancer treatment, types of cancers", "The body: mouth and throat", "Radiotherapy, side effects", "Mouth care and chemotherapy, talking about chemotherapy", "Breast and cervical cancers"],
             ["Lung cancer, writing to a GP after treatment", "Palliative care", "Communicating with relatives about end-of-life care, DNAR charts", "Language review", "End-of-course review"],
         ]),
    dict(n=3, entry="CSE 7 / IELTS 7 / C1",
         desc="Level 3 is for those who can understand complex ideas, communicate with fluency and spontaneity, and write and speak clearly and in detail on a wide range of subjects.",
         points=["Paper by paper, question by question focus",
                 "Essential test strategies and techniques",
                 "OET-specific language development across the four skills",
                 "Practice test questions and mock exams"],
         extra=["Plus! 4 x open OET lessons every week", "Final preparation level required to be ready to book OET"],
         # (week title, study unit, video shorts)
         weeks=[
             ("Introduction & Overview",
              ["Introduction to OET Nursing", "Introduction to OET Listening and Reading", "Introduction to OET Writing and Speaking", "Grammar focus – articles"],
              ["5 study tips to pass OET", "Learning OET vocabulary", "Understanding the criteria in OET Writing", "Understanding the linguistic criteria in OET Speaking", "Understanding the clinical communication criteria in OET Speaking"]),
             ("Listening",
              ["Medical Listening skills 1", "Medical Listening skills 2", "Listening Part A 1", "Listening Part A", "Grammar focus – modals and modality 1"],
              ["Using the Transcript in Listening Part A", "Listening skills – how not to lose your place in Listening Part A", "Tips for spelling in OET Listening Part A"]),
             ("Reading",
              ["Reading academic texts 1", "Reading academic texts 2", "Reading Part A 1", "Reading Part A 2", "Grammar focus – adjectives and adjectival phrases"],
              []),
             ("Writing",
              ["Understanding the case notes 1", "Understanding the case notes 2", "Describing the patient journey 1 – past medical history, surgical procedures", "Describing the patient journey 2 – medical treatment, tests, complications", "Grammar focus – clauses"],
              ["How to express purpose", "Selecting information from the case notes", "Selecting information for another healthcare professional", "OET Writing skills – articles", "OET Writing skills – using time references"]),
             ("Speaking",
              ["The OET Speaking assessment criteria", "Starting the test – warm up conversation", "Starting the role play", "Grammar focus – questions"],
              ["OET Speaking criteria – fluency", "OET Speaking criteria – intelligibility"]),
             ("Listening",
              ["Listening Part C – attitude and opinion", "Listening Part C – presentations, interviews", "Listening to talks 1", "Listening to talks 2", "Listening to talks 3", "Grammar focus – phrasal verbs 1"],
              ["Using the transcript in Listening Part C", "How not to lose your place in Listening Part C"]),
             ("Reading",
              ["Medical academic reading skills", "Text analysis skills 1", "Text analysis skills 2", "Text analysis skills 3", "Text analysis skills 4", "Reading Part C – question types, practice", "Grammar focus – verb patterns"],
              ["Using the structure of a paragraph to answer reading questions fast", "Understanding the language in OET Reading C", "How to understand research reports in Reading C", "Linking and Cohesion in Reading C"]),
             ("Writing",
              ["Writing the letter 1 – structure, organising the case notes", "Writing the letter 2 – planning and writing the letter", "Grammar focus – passives"],
              ["OET Writing criteria – content", "OET Writing criteria – conciseness and clarity", "OET Writing skills – present perfect v past simple", "OET Writing skills – using the passive"]),
             ("Speaking",
              ["Communicating effectively – giving explanations", "Communicating effectively – giving information and advice", "Communicating effectively – describing and comparing medications", "Grammar focus – talking about the future – ‘to be…’ expressions"],
              ["OET Speaking criteria – resources of grammar and expression", "OET Speaking criteria – relationship building"]),
             ("Revision & Mock test",
              ["Revision of work done to date", "Mock test", "Grammar focus – reported speech 1"],
              []),
             ("Listening",
              ["Listening Part B – handover", "Listening Part B – safety briefing", "Grammar focus – modals and modality 2"],
              ["Using the transcript in Listening Part B"]),
             ("Reading",
              ["Reading Part B – procedure texts, policy docs", "Reading Part B – hospital guidelines, manuals", "Reading Part B – emails, memos, patient leaflets, practice", "Grammar focus – superlatives and modifiers"],
              ["Identifying the main idea of a paragraph"]),
             ("Writing",
              ["Discharge planning 1 – making requests, the discharge plan", "Discharge planning 2 – giving instructions, care after discharge", "Grammar focus – conjunctions"],
              ["OET Writing criteria – genre and style", "OET Writing criteria – organisation and layout", "OET Writing skills – linking phrases", "OET Writing skills – relative clauses"]),
             ("Speaking",
              ["Role play practice 1", "Role play practice 2", "Role play practice 3", "Grammar focus – hedging"],
              ["How to deal with patients in OET Speaking", "OET Speaking criteria – the patient’s perspective", "OET Speaking criteria – providing structure", "OET Speaking criteria – appropriateness"]),
             ("Listening",
              ["Listening practice test questions – Part A", "Listening practice test questions – Part B", "Listening practice test questions – Part C", "Grammar focus – phrasal verbs 2"],
              ["Strategies to pass Listening Part A", "Strategies to pass Listening Part B", "Strategies to pass Listening Part C", "OET Listening sample test"]),
             ("Reading",
              ["Reading practice test questions – Part A", "Reading practice test questions – Part B", "Reading practice test questions – Part C", "Grammar focus – reported speech 2"],
              ["Strategies to pass Reading Part A", "Strategies to pass Reading Part B", "Strategies to pass Reading Part C", "OET Reading sample test"]),
             ("Writing",
              ["Writing practice test questions", "Analysing sample letters", "Grammar focus – passives and reporting"],
              ["OET Writing criteria – language", "OET Writing skills – reported speech", "OET Writing sample test"]),
             ("Speaking",
              ["Speaking role play cards and analysis", "Grammar focus – conditionals and conjunctions"],
              ["OET Speaking role play – sample test", "OET Speaking criteria – gathering information", "OET Speaking criteria – giving information"]),
             ("Revision & Mock test",
              ["Revision", "Mock test"],
              ["OET tips on test day", "OET exam last minute preparation"]),
             ("Revision & Mock test",
              ["Revision", "Mock test"],
              []),
         ]),
]


def oet_sections(c, p):
    """COURSE OVERVIEW and ONLINE COURSE CONTENT for the OET page, from the three brochures."""
    pdf = lambda n: f"{p}assets/docs/oet-level-{n}.pdf"
    scores = "".join(f"<tr><td>{a}</td><td>{e(b)}</td><td>{e(c_)}</td></tr>" for a, b, c_ in OET_SCORES)

    cards = []
    for L in OET_LEVELS:
        n = L["n"]
        cards.append(f"""
      <article class="oet-card">
        <a class="oet-card-img" href="{pdf(n)}" target="_blank" rel="noopener" aria-label="Open the Level {n} brochure (PDF, opens in a new tab)">
          <img src="{p}assets/img/oet-level-{n}.jpg" alt="" loading="lazy"></a>
        <div class="oet-card-body">
          <h3>Level {n}</h3>
          <p class="oet-entry"><span>Entry requirement</span>{e(L['entry'])}</p>
          <p class="oet-desc">{e(L['desc'])}</p>
          <a class="btn btn-ghost oet-pdf" href="{pdf(n)}" target="_blank" rel="noopener" aria-label="Read more: Level {n} brochure (PDF, opens in a new tab)">Read more {ARROW}</a>
        </div>
      </article>""")

    def week_panel(lv, i, w):
        n = lv["n"]
        if isinstance(w, tuple):
            title, study, video = w
            inner = f'<p class="wk-sub">Study unit</p><ul>{"".join(f"<li>{e(x)}</li>" for x in study)}</ul>'
            if video:
                inner += f'<p class="wk-sub">Video shorts</p><ul>{"".join(f"<li>{e(x)}</li>" for x in video)}</ul>'
            head = f'Week {i + 1}<span>{e(title)}</span>'
        else:
            inner = f'<ul>{"".join(f"<li>{e(x)}</li>" for x in w)}</ul>'
            head = f"Week {i + 1}"
        return (f'<div class="unit-panel" role="tabpanel" id="oet{n}-wk-{i}" aria-labelledby="oet{n}-tab-{i}">'
                f'<h3>{head}</h3>{inner}</div>')

    def week_tab(lv, i, w):
        n = lv["n"]
        on = ' aria-selected="true"' if i == 0 else ' aria-selected="false" tabindex="-1"'
        label = f'Week {i + 1}' + (f'<small>{e(w[0])}</small>' if isinstance(w, tuple) else "")
        return f'<button type="button" class="unit-tab" role="tab" id="oet{n}-tab-{i}" aria-controls="oet{n}-wk-{i}"{on}><span>{label}</span></button>'

    switch, panes = [], []
    for k, L in enumerate(OET_LEVELS):
        n, W = L["n"], L["weeks"]
        on = ' aria-selected="true"' if k == 0 else ' aria-selected="false" tabindex="-1"'
        switch.append(f'<button type="button" class="oet-lv" role="tab" id="oet-lv-{n}" aria-controls="oet-pane-{n}"{on}>Level {n}</button>')
        W = W[:10]   # the page shows weeks 1 to 10; the brochure has the full course
        left = "".join(week_tab(L, i, w) for i, w in enumerate(W[:5]))
        right = "".join(week_tab(L, i + 5, w) for i, w in enumerate(W[5:]))
        panels = "".join(week_panel(L, i, w) for i, w in enumerate(W))
        hidden = "" if k == 0 else " hidden"
        panes.append(f"""
    <div class="oet-pane" role="tabpanel" id="oet-pane-{n}" aria-labelledby="oet-lv-{n}"{hidden}>
      <div class="units-x oet-weeks{' titled' if isinstance(W[0], tuple) else ''}">
        <div class="unit-tabs left" role="tablist" aria-label="Level {n}, weeks 1 to 5">{left}</div>
        <div class="unit-stage"><span class="unit-blob" aria-hidden="true"></span>{panels}</div>
        <div class="unit-tabs right" role="tablist" aria-label="Level {n}, weeks 6 to 10">{right}</div>
      </div>
      <p class="oet-pane-pdf"><a href="{pdf(n)}" target="_blank" rel="noopener" aria-label="Read full details: Level {n} brochure (PDF, opens in a new tab)">Read full details {ARROW}</a></p>
    </div>""")

    return f"""
  <section id="overview" class="doc-block oet-overview">
    <p class="eyebrow doc-label">Course overview</p>
    <div class="oet-intro">
      <div>
        <h2>Convenient empowerment of knowledge for <span class="accent">healthcare professionals.</span></h2>
        <p class="oet-sub">Who it's for</p>
        <p class="cm-who">{e(c['who'])}</p>
        <p class="oet-sub">About the programme</p>
        {"".join(f"<p>{e(t)}</p>" for t in c["overview"])}
        <p>{e(OET_INTRO[1])}</p>
      </div>
      <div class="oet-gain-wrap">
        <div class="cm-gain oet-gain">
          <span class="oet-gain-dots" aria-hidden="true"></span>
          <p class="eyebrow doc-label">What you'll gain</p>
          <ul>{"".join(f"<li>{e(t)}</li>" for t in c["outcomes"])}</ul>
        </div>
      </div>
    </div>
    <div class="oet-cards">{''.join(cards)}
    </div>
    <div class="oet-level-check">
      <span class="oet-lc-mark" aria-hidden="true">?</span>
      <div>
        <h3>Which level is right for me?</h3>
        <p>Complete the online English evaluation to check your current English level. If your English level is higher than the Level 1 entry requirement, you can move straight to Level 2 or Level 3.</p>
        <a class="btn btn-primary" href="{p}courses/english-level-check.html">English level check {ARROW}</a>
      </div>
      <table class="oet-scores">
        <thead><tr><th scope="col">Total score</th><th scope="col">Level</th><th scope="col">CEFR level</th></tr></thead>
        <tbody>{scores}</tbody>
      </table>
    </div>
  </section>
  <section id="content" class="doc-block doc-content oet-content">
    <p class="eyebrow doc-label">Online course content</p>
    <h2>20 weeks, <span class="accent">week by week.</span></h2>
    <div class="oet-switch-row">
      <div class="oet-switch" role="tablist" aria-label="Course level">{''.join(switch)}</div>
      <p class="oet-first10">A look at the first 10 weeks</p>
    </div>
    {''.join(panes)}
  </section>"""


# Postgraduate courses: QMUL programmes we offer, from our course offer (assets/docs/lme-qmul-course-offer.pdf).
PG_OFFER_PDF = "assets/docs/lme-qmul-course-offer.pdf"


def pg_sections(c, p):
    """COURSE OVERVIEW for the postgraduate page, in the OET page layout, with a button to our QMUL course offer."""
    pdf = p + PG_OFFER_PDF
    return f"""
  <section id="overview" class="doc-block oet-overview pg-overview">
    <p class="eyebrow doc-label">Course overview</p>
    <div class="oet-intro">
      <div>
        <h2>A UK postgraduate qualification, <span class="accent">without relocating.</span></h2>
        <p class="oet-sub">Who it's for</p>
        <p class="cm-who">{e(c['who'])}</p>
        <p class="oet-sub">About the programme</p>
        {"".join(f"<p>{e(t)}</p>" for t in c["overview"])}
        <a class="btn btn-primary pg-pdf-btn" href="{pdf}" target="_blank" rel="noopener" aria-label="View our QMUL course offer (PDF, opens in a new tab)">View our QMUL course offer {ARROW}</a>
      </div>
      <div class="oet-gain-wrap">
        <div class="cm-gain oet-gain">
          <span class="oet-gain-dots" aria-hidden="true"></span>
          <p class="eyebrow doc-label">What you'll gain</p>
          <ul>{"".join(f"<li>{e(t)}</li>" for t in c["outcomes"])}</ul>
        </div>
      </div>
    </div>
  </section>"""


def build_course_modern(c, hero_img=None, extra="", show_faqs=True, show_related=True, faq_cls="", hero_cls=""):
    """A course page in the English for doctors layout: header (photo, or navy until one is supplied),
    Key details bar, then the course's own text: who it's for, about, what you'll gain, FAQs.
    The wording comes unchanged from the course data."""
    p = "../"
    apply = f"{p}contact.html?type=individual&amp;course={c['slug']}"
    cat_label = next(l for k, l, _ in CATEGORIES if k == c["cat"])
    details = "".join(f'<div class="kd-item"><dt>{l}</dt><dd>{v}</dd></div>' for l, v in [
        ("Format", e(c['fmt'])), ("Length", e(c['length'])), ("Starts", e(c['start']))])
    overview = "".join(f"<p>{e(t)}</p>" for t in c["overview"])
    outcomes = "".join(f"<li>{e(t)}</li>" for t in c["outcomes"])
    group = f' name="faq-{c["slug"]}"' if faq_cls else ""   # one answer open at a time
    faqs = "".join(f'<details class="cm-faq"{group}><summary>{e(q)}<span class="plus" aria-hidden="true"></span></summary><p>{e(a)}</p></details>'
                   for q, a in c["faqs"])
    related = [x for x in COURSES if x["cat"] == c["cat"] and x["slug"] != c["slug"]][:3]
    rel = "".join(edu_card(x, p) for x in related)
    style = f' style="background-image:url(\'{p}assets/img/{hero_img}\')"' if hero_img else ""
    hero_cls = "course-hero" + ("" if hero_img else " no-photo") + (f" {hero_cls}" if hero_cls else "")
    body = f"""
<section class="{hero_cls}"{style}><div class="wrap doc-wrap">
  <p class="crumbs"><a href="{p}education.html">Education and training</a> › <a href="{p}education.html#{c['cat']}">{e(cat_label)}</a></p>
  <p class="eyebrow">{e(cat_label)}</p>
  <h1>{e(c['title'])}</h1>
  <p class="lead">{e(c['short'])}</p>
</div></section>
<div class="wrap doc-wrap kd-wrap">
  <div class="key-details kd-4" aria-label="Key details">
    <p class="kd-title">Key details</p>
    <dl class="kd-list">{details}</dl>
    <a class="btn btn-primary kd-btn" href="{apply}">Apply or enquire {ARROW}</a>
  </div>
</div>
<section class="block tint doc-section"><div class="wrap doc-wrap">
  {extra or f"""<div class="cm-top">
    <div>
      <p class="eyebrow doc-label">Who it's for</p>
      <p class="cm-who">{e(c['who'])}</p>
      <p class="eyebrow doc-label">About the programme</p>
      <div class="cm-about">{overview}</div>
    </div>
    <div class="cm-gain">
      <p class="eyebrow doc-label">What you'll gain</p>
      <ul>{outcomes}</ul>
    </div>
  </div>"""}
  {f"""<div class="cm-faqs {faq_cls}">
    <p class="eyebrow doc-label">Frequently asked questions</p>
    {faqs}
  </div>""" if show_faqs else ""}
</div></section>
{f"""<section class="block white"><div class="wrap">
  {section_head("Related programmes", "You may also ", "be interested in.")}
  <div class="ec-grid ec-grid-rel">{rel}</div>
</div></section>""" if show_related else ""}
"""
    page(f"courses/{c['slug']}.html", plain(c["title"]), c["short"] + " " + plain(c["who"]), body,
         active=f"courses/{c['slug']}.html")


def build_course(c):
    if c["slug"] == "english-for-doctors":
        return build_english_for_doctors(c)
    if c["slug"] == "english-for-nurses":
        return build_english_for_nurses(c)
    if c["slug"] == "english-for-gps":
        return build_english_for_gps(c)
    if c["slug"] == "english-for-radiography":
        return build_english_for_radiography(c)
    if c["slug"] == "english-for-pandemics":
        return build_english_for_pandemics(c)
    if c["slug"] == "medical-terminology":
        return build_medical_terminology(c)
    if c["slug"] == "medical-academic-writing":
        return build_medical_academic_writing(c)
    if c["slug"] == "writing-for-publication":
        return build_writing_for_publication(c)
    if c["slug"] == "ielts-preparation":
        return build_ielts_preparation(c)
    if c["slug"] == "english-level-check":
        return build_english_level_check(c)
    if c["slug"] == "medical-observership":
        return build_medical_observership(c)
    if c["slug"] == "leadership-in-healthcare":
        return build_leadership(c)
    if c["slug"] == "elderly-care-training":
        return build_elderly_care(c)
    if c["slug"] == "medical-student-camp":
        return build_medical_student_camp(c)
    if c["slug"] == "oet-preparation":
        return build_course_modern(c, extra=oet_sections(c, "../"), show_faqs=False)   # FAQs hidden for now
    if c["slug"] == "postgraduate-courses":
        return build_course_modern(c, hero_img="queens-building.jpg", hero_cls="pg-hero", extra=pg_sections(c, "../"), show_related=False, faq_cls="faq-x")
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
    rel = "".join(edu_card(x, p) for x in related)
    rel_html = (f'<section class="block white"><div class="wrap">'
                f'{section_head("Related programmes", "You may also ", "be interested in.")}'
                f'<div class="ec-grid ec-grid-rel">{rel}</div></div></section>') if related else ""
    crumbs = (f'<p class="crumbs"><a href="{p}education.html">Education and training</a> › '
              f'<a href="{p}education.html#{c["cat"]}">{e(cat_label)}</a></p>')
    body = f"""
<section class="course-hero no-photo page-hero"><div class="wrap doc-wrap">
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
      <dt>Starts</dt><dd>{e(c['start'])}</dd>
    </dl>
    <a class="btn btn-primary" href="#enquire">Apply or enquire {ARROW}</a>
    {chat_buttons(p)}
  </aside>
</div></section>
{rel_html}
"""
    page(f"courses/{c['slug']}.html", plain(c["title"]), c["short"] + " " + plain(c["who"]), body,
         active=f"courses/{c['slug']}.html")


def build_about():
    def person(n, r):
        img = TEAM_PHOTOS.get(n)
        photo = f'<img src="assets/img/{img}" alt="{e(n)}" loading="lazy">' if img else ""
        return (f'<li><div class="person"><div class="person-photo">{photo}</div>'
                f'<div class="person-card"><h3>{e(n)}</h3><p>{e(r)}</p></div></div></li>')
    team = "".join(person(n, r) for n, r in TEAM)
    body = f"""
{page_head('About us', 'Connecting UK healthcare ', 'expertise with the world.',
           'London Medical Exchange is a healthcare consultancy and education provider, working with organisations and professionals across the UK, China and beyond.')}
<section class="block purpose"><div class="wrap purpose-grid">
  <div class="purpose-photo"><img src="assets/img/clinical-training.jpg" alt="Healthcare professionals learning together with virtual reality headsets" loading="lazy"></div>
  <div class="purpose-text">
    <p class="eyebrow">Our purpose</p>
    <h2>Innovation for <span class="accent">improved healthcare.</span></h2>
    <p class="purpose-lead">We believe that by sharing knowledge, resources and best practice, we can work together to create a healthier world for all.</p>
    <p class="purpose-item"><strong class="purpose-key">For organisations,</strong> we provide consultancy across strategy, workforce development, hospital partnerships, medical conferences, procurement and medical technology, and managed healthcare services.</p>
    <p class="purpose-item"><strong class="purpose-key">For healthcare professionals,</strong> we offer clinical observerships in London, medical English and exam preparation, online postgraduate study and professional development.</p>
    <p class="purpose-item">We are committed to excellence, integrity and innovation in everything we do.</p>
  </div>
</div></section>
<section class="block team-section"><div class="wrap">
  {section_head('Leadership', 'Meet our ', 'team.')}
  <ul class="people">{team}</ul>
  <p class="people-foot">A team in London and Shanghai with experience across clinical practice, education and international healthcare.</p>
</div></section>
{cta_band('', text='', big=True)}
"""
    body = body.replace('class="wrap', 'class="wrap wide')   # this page uses the wider 1440px content width
    page("about.html", "About us",
         "London Medical Exchange is a healthcare consultancy and education provider with offices in London and Shanghai, connecting UK healthcare expertise with organisations and professionals worldwide.",
         body, active="about.html")


def build_contact():
    c = CONFIG
    body = f"""
<section class="ct2-section">
  <div class="ct2">
    <aside class="ct2-side">
      <img class="ct2-logo" src="assets/lme-white.png" alt="London Medical Exchange" loading="lazy">
      <div class="ct2-office">
        <h2>London</h2>
        <address><span class="addr">One Ariel Way, White City<br>London W12 7SL, United Kingdom</span>
          <a href="mailto:{c['email']}">{c['email']}</a>
          <a href="tel:{c['phone_link']}">{c['phone']}</a>
          <span class="ct2-hours">Monday - Friday: 9am - 5pm</span></address>
      </div>
      <div class="ct2-office">
        <h2>Shanghai</h2>
        <address><span class="addr">3288, Building 5, No. 59 Xi North Road<br>Luxiang, Jinshan District, Shanghai, China</span>
          <a href="mailto:{c['china_email']}">{c['china_email']}</a></address>
      </div>
    </aside>
    <div class="ct2-main">
      <h1 class="ct2-title">Let's Get In Touch!</h1>
      {enquiry_form('', heading='How can we help?', reply_note=False, submit_label='Submit')}
    </div>
  </div>
</section>
"""
    page("contact.html", "Book a consultation",
         "Contact London Medical Exchange in London or Shanghai to book a consultation, or enquire about our education programmes, by form, phone, email, WhatsApp or WeChat.",
         body, active="contact.html")


LEGAL_NOTICE = ('<p class="notice"><strong>Draft for review.</strong> This page is a starting template. '
                'Please have it checked by a qualified adviser and complete the highlighted details before publishing.</p>')


def build_privacy():
    c = CONFIG
    mail = f'<a href="mailto:{c['email']}">{c['email']}</a>'
    sections = [
        ("Who we are", f"""<ul>
<li>{c['legal_name'].strip()} ("London Medical Exchange", "we", "us") is the controller of your personal data.</li>
<li><strong>Company number:</strong> {c['company_number']} (registered in England and Wales)</li>
<li><strong>Registered office:</strong> {c['registered_office']}</li>
<li><strong>Data protection:</strong> we are registered with the Information Commissioner's Office (ICO) under number {c['ico_number']}.</li>
<li>We handle your data in line with UK data protection law (<a href="https://www.gov.uk/data-protection" target="_blank" rel="noopener">UK GDPR</a> and the Data Protection Act 2018).</li>
</ul>
<p class="policy-gap">Contact us about privacy at {mail} or by post to our registered office.</p>"""),
        ("What we collect", """<ul>
<li><strong>Enquiry details:</strong> your name, email, phone or WhatsApp number, country, profession or organisation, the programme you are interested in and your message.</li>
<li><strong>Application details:</strong> for courses and observerships, information such as your qualifications, CV, professional registration, passport details for visa letters, and emergency contacts.</li>
<li><strong>Payment details:</strong> we do not take payments on this website, so we do not collect card or other payment details here.</li>
</ul>"""),
        ("How we use it and our legal basis", """<table class="policy-table">
<tr><th>Purpose</th><th>Legal basis</th></tr>
<tr><td>Replying to your enquiry</td><td>Legitimate interests, or steps taken at your request before entering a contract</td></tr>
<tr><td>Processing your application and delivering your course or placement</td><td>Contract</td></tr>
<tr><td>Arranging accommodation, visa letters and travel</td><td>Contract</td></tr>
<tr><td>Keeping financial and legal records</td><td>Legal obligation</td></tr>
</table>"""),
        ("Who we share it with", """<p>We share your information only where necessary, with:</p>
<ul>
<li>our UK clinical and academic partners, for your placement or course</li>
<li>accommodation and transport providers</li>
<li>our office in Shanghai</li>
<li>service providers who help us run our business, such as email and IT providers</li>
</ul>
<p>We never sell your data.</p>"""),
        ("International transfers", """<ul>
<li>Because we have an office in Shanghai, your data may be transferred from the UK to China.</li>
<li>Where we transfer data outside the UK, we use appropriate safeguards as required by UK data protection law, such as the UK International Data Transfer Agreement.</li>
</ul>"""),
        ("How long we keep it", """<ul>
<li>We keep the personal data we collect for one year, unless the law requires us to keep it longer (for example, financial records).</li>
</ul>"""),
        ("Your rights", f"""<p>You have the right to:</p>
<ul>
<li>access, correct or delete your data</li>
<li>restrict or object to how we use it</li>
<li>data portability</li>
<li>withdraw consent at any time</li>
</ul>
<p>To use these rights, email {mail}. If you are unhappy with how we handle your data, you can complain to the Information Commissioner's Office at <a href="https://ico.org.uk/make-a-complaint/" target="_blank" rel="noopener">ico.org.uk</a>.</p>"""),
        ("Cookies", """<ul>
<li>This website does not use cookies or tracking technologies.</li>
</ul>"""),
    ]
    slug = lambda t: "pp-" + re.sub(r"[^a-z]+", "-", t.lower()).strip("-")
    secs = "".join(f'<section class="policy-sec" id="{slug(t)}"><h2><span class="n">{i}.</span> {e(t)}</h2>{b}</section>'
                   for i, (t, b) in enumerate(sections, 1))
    body = f"""
<section class="course-hero no-photo page-hero"><div class="wrap doc-wrap"><h1>Privacy policy</h1>
<p class="lead">How we collect, use and protect your personal information.</p></div></section>
<section class="block"><div class="wrap wide policy">
<article class="policy-doc">
<p class="policy-date">Last updated: 23, December 2026</p>
{secs}
</article>
</div></section>"""
    page("privacy.html", "Privacy policy",
         "How London Medical Exchange collects, uses and protects your personal information, and your rights under UK data protection law.", body)


def build_terms():
    c = CONFIG
    body = f"""
<section class="course-hero no-photo page-hero"><div class="wrap doc-wrap"><h1>Terms and conditions</h1>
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
<section class="course-hero no-photo page-hero"><div class="wrap doc-wrap"><h1>Page not found</h1>
<p class="lead">Sorry, we couldn't find that page. It may have moved as part of our new website.</p></div></section>
<section class="block"><div class="wrap"><p><a class="btn btn-primary" href="/index.html">Go to the home page</a> <a class="btn btn-ghost" href="/education.html">Education and training</a></p></div></section>"""
    page("404.html", "Page not found", "This page could not be found.", body)


def build_sitemap():
    pages = ["", "consultancy.html", "education.html", "about.html",
             "contact.html", "privacy.html", "terms.html"]
    pages += [course_url(c) for c in COURSES]
    urls = "".join(f"<url><loc>{CONFIG['site_url']}/{lang}{p}</loc></url>"
                   for lang in ("", "zh/", "ja/", "ar/") for p in pages)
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
    build_about()
    build_contact()
    build_privacy()
    build_terms()
    build_404()
    for c in COURSES:
        build_course(c)
    build_sitemap()
    import i18n
    report = i18n.build(OUT, ROOT, CONFIG["site_url"])
    n = len(list(OUT.rglob("*.html")))
    print(f"Built {n} pages into {OUT} (" + "; ".join(report) + ")")


if __name__ == "__main__":
    main()
