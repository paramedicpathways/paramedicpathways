# Verdicts shown in the "Likely outcome for you" box on each country page.
# Key: "<FROM>:<LEVEL>" with levels as defined in assets/site.js (LEVELS).
# t: yes | maybe | no.  Keep each to a headline plus two or three sentences.
# Run: python3 tools/verdicts.py  (rewrites the <script id="verdicts"> block in each page)
import json, re, os

V = {}

# ---------------- Destination: Canada ----------------
V['canada'] = {
 'UK:grad': ('yes','Primary Care Paramedic, once you are HCPC-registered','COPR’s pre-approved pathway needs a UK paramedic degree recognised by the HCPC and current HCPC registration. In Alberta, Saskatchewan, Manitoba, Nova Scotia, PEI and Newfoundland and Labrador it leads to an assessment at PCP level and then COPR’s exam. BC, Ontario, Quebec and New Brunswick assess you themselves.'),
 'UK:para': ('yes','Usually licensed at Primary Care Paramedic (PCP) level','The UK is on COPR’s pre-approved pathway: a UK degree and current HCPC registration lead to PCP in the six COPR provinces, followed by COPR’s exam. BC, Ontario, Quebec and New Brunswick run their own assessments; expect a similar starting level there.'),
 'UK:adv': ('maybe','Expect to start at PCP, whatever your UK experience','The pre-approved pathway places UK paramedics at PCP only. Advanced Care (ACP) means COPR’s standard assessment or Canadian ACP education, and many services fill ACP posts internally by seniority.'),
 'IE:emt': ('no','Not covered by the fast route','COPR’s pre-approved pathway is for degree-qualified PHECC paramedics. An Irish EMT would go through the standard assessment, and most should expect to need Canadian PCP training; EMR is the entry-level role.'),
 'IE:para': ('yes','Usually Primary Care Paramedic (PCP) level','With an Irish paramedic degree and PHECC registration you can use COPR’s pre-approved pathway at PCP level. If you qualified through the older in-service route without a degree, expect COPR’s standard assessment instead.'),
 'IE:ap': ('maybe','Expect to start at PCP','Advanced Paramedics are not pre-approved for ACP. You can use the pre-approved pathway at PCP if you hold the degree, then seek ACP through COPR’s standard assessment or Canadian ACP education.'),
 'AU:grad': ('yes','Primary Care Paramedic, once you are Ahpra-registered','COPR’s pre-approved pathway needs an Australian paramedicine degree and current Ahpra registration, and leads to PCP and COPR’s exam in the six COPR provinces.'),
 'AU:para': ('yes','Usually PCP; conditional ACP in Nova Scotia','The pre-approved pathway places Australian degree paramedics at PCP. Nova Scotia alone offers a conditional Advanced Care licence to currently registered Australian paramedics while they complete bridging education.'),
 'AU:icp': ('maybe','Usually PCP to start, with ACP possible in places','Intensive care or critical care experience does not change the pre-approved level, which is PCP. Nova Scotia offers a conditional ACP licence, and BC has reportedly licensed some ICP or CCP paramedics at ACP after assessment.'),
 'NZ:grad': ('yes','Primary Care Paramedic, once you are registered','The pre-approved pathway needs a New Zealand paramedicine degree and current Paramedic Council registration, and leads to PCP and COPR’s exam in the six COPR provinces.'),
 'NZ:emt': ('no','Not covered by the fast route','The pre-approved pathway needs Paramedic Council registration. An unregistered EMT goes through COPR’s standard assessment and should expect to need Canadian PCP training.'),
 'NZ:para': ('yes','Usually PCP; conditional ACP in Nova Scotia','The pre-approved pathway places registered New Zealand degree paramedics at PCP. Nova Scotia offers a conditional Advanced Care licence while you complete bridging education.'),
 'NZ:icp': ('maybe','Usually PCP to start, with ACP possible in places','ICP, CCP and ECP experience does not change the pre-approved level. Nova Scotia offers a conditional ACP licence, and BC has reportedly licensed some ICP or CCP paramedics at ACP after assessment.'),
 'US:emt': ('maybe','Emergency Medical Responder (EMR) at most','COPR’s pre-approved pathway places US EMTs and AEMTs with National Registry and state registration at EMR in the COPR provinces. Working as a paramedic means Canadian PCP training.'),
 'US:para': ('yes','Usually Primary Care Paramedic (PCP) level','A CAAHEP-accredited paramedic programme plus NREMT and state paramedic registration is pre-approved at PCP in the six COPR provinces. An associate degree is not treated as equivalent to ACP; Saskatchewan fully assesses bachelor’s graduates for ACP on request.'),
 'US:cc': ('maybe','PCP via the fast route; ACP only through full assessment','Critical care or flight experience does not change the pre-approved level. A full assessment for ACP is possible in some provinces, and many paramedics start as PCPs and move up internally.'),
}

# ---------------- Destination: Australia ----------------
V['australia'] = {
 'CA:pcp': ('no','Not eligible on a PCP qualification alone','Ahpra’s floor for the competence assessment is a qualification comparable to an Australian advanced diploma or associate degree. PCP programmes, whether one-year certificates or Ontario’s two-year diploma, are unlikely to meet it, and experience does not raise the level. The route is an Australian paramedicine degree, possibly with credit; patient transport work is a common stepping stone. Medicine Hat College’s 2019 paramedic degree is the exception: it is on the recognised list.'),
 'CA:acp': ('maybe','Possibly the competence assessment','If your ACP qualification is comparable to an Australian advanced diploma or associate degree and was recognised by your regulator, Ahpra can send you to the Board’s competence assessment (about AUD 3,500, in person). An externally accredited bachelor’s degree may be accepted outright. Ahpra decides on the qualification, not on years of experience.'),
 'CA:ccp': ('maybe','Depends on your underlying qualification','Ahpra assesses academic level, so a CCP is judged on the ACP or degree beneath it. At advanced-diploma level or above you may get the competence assessment; a bachelor’s may be accepted outright.'),
 'US:emt': ('no','Not eligible','EMT and AEMT training is well below the level Ahpra accepts. The route is an Australian paramedicine degree.'),
 'US:para': ('maybe','Depends on your degree: certificate no, associate possibly, bachelor’s likely','Ahpra’s floor for the competence assessment is a qualification comparable to an Australian advanced diploma or associate degree, so a paramedic certificate is unlikely to qualify and an associate degree may. An externally accredited bachelor’s can be accepted outright; UMBC’s 2016 degree is on the recognised list. Experience does not raise the level.'),
 'US:cc': ('maybe','Depends on your underlying qualification','Ahpra judges the academic level of your paramedic education, not your role. With an associate degree you may get the competence assessment; with an accredited bachelor’s you may be accepted outright.'),
 'UK:grad': ('yes','Apply straight for registration if your degree is listed','About 70 UK paramedic degrees are on Ahpra’s recognised list, most from a stated year. If your university, title and year match, you skip the qualification assessment.'),
 'UK:para': ('yes','Usually straight to registration','UK paramedic degrees on the recognised list go straight to registration. Older routes such as a diploma of higher education or IHCD training are assessed individually and may lead to the competence assessment or fall short.'),
 'UK:adv': ('yes','Register as a paramedic; services set advanced levels','Ahpra has one paramedic registration. Intensive care and other advanced roles are set by each ambulance service, which may recognise your experience.'),
 'IE:emt': ('no','Not eligible','EMT training is below the level Ahpra accepts. The route is an Australian paramedicine degree.'),
 'IE:para': ('maybe','Depends on your qualification','Limerick’s 2020-onwards degree goes straight to registration. Paramedics trained through the older in-service route are assessed individually against Ahpra’s academic levels.'),
 'IE:ap': ('maybe','Depends on your qualification','UCD’s postgraduate diploma in emergency medical science (2010 onwards) is on the recognised list; otherwise Ahpra assesses your qualifications together.'),
 'NZ:grad': ('yes','Registration through Trans-Tasman mutual recognition','Once you hold New Zealand registration and a practising certificate, you can register in Australia without a qualification assessment.'),
 'NZ:emt': ('no','Only Paramedic Council registration carries across','Trans-Tasman recognition needs New Zealand paramedic registration. Without it you would need a paramedicine degree.'),
 'NZ:para': ('yes','Registration through Trans-Tasman mutual recognition','Current New Zealand registration lets you register in the same category without a qualification assessment; Ahpra says these applications are assessed within 30 days.'),
 'NZ:icp': ('yes','Register as a paramedic; services set advanced levels','You register through Trans-Tasman recognition. Intensive care and other advanced roles are set by each Australian service.'),
}

# ---------------- Destination: New Zealand (Canada and US origins so far) ----------------
V['new-zealand'] = {
 'AU:grad': ('yes','Registration through Trans-Tasman mutual recognition','You must be registered in Australia first. Then you hold deemed registration once the Council has your documents.'),
 'AU:para': ('yes','Registration through Trans-Tasman mutual recognition','Current Australian registration lets you register without a competence review. Lapsed registration does not qualify.'),
 'AU:icp': ('yes','Register as a paramedic, then seek an endorsement or authority','Registration is through Trans-Tasman recognition. Critical care and extended care practice need a Council endorsement or an employer authority to practise.'),
 'CA:pcp': ('maybe','Unlikely on a PCP qualification alone','The Council compares overseas qualifications with the New Zealand paramedicine degree, case by case, and gives no preliminary view. A PCP programme is unlikely to be found equivalent on its own; recent experience and further study help. It may refer you to a short competence assessment rather than a new degree.'),
 'CA:acp': ('maybe','Possible, case by case','An ACP qualification with experience is a stronger case against the New Zealand degree standard. If your evidence falls short, the Council may refer you to its competence assessment.'),
 'CA:ccp': ('maybe','Possible, case by case','The Council judges your qualifications and experience together. Critical care practice in New Zealand also needs a Council endorsement or employer authority.'),
 'US:emt': ('no','Not eligible','The New Zealand standard is a paramedicine degree, and EMT training is well short of it.'),
 'US:para': ('maybe','Depends on your degree','The Council compares your qualification with the New Zealand paramedicine degree, case by case. A certificate is unlikely to be found equivalent, an associate degree with experience is a stronger case, and a paramedic bachelor’s is the closest match.'),
 'US:cc': ('maybe','Possible, case by case','The Council weighs your degree level and experience together. Critical care practice also needs an endorsement or employer authority.'),
}

# ---------------- Destination: UK (Canada and US origins so far) ----------------
V['united-kingdom'] = {
 'CA:pcp': ('maybe','Possible, but expect close scrutiny','The HCPC weighs training and experience together rather than setting a hard degree rule for international applicants, but UK paramedics now train to degree level. A short PCP certificate may fall short, and you may be asked to a test of competence.'),
 'CA:acp': ('maybe','A stronger case','ACP education plus experience is closer to the UK standard of proficiency. The HCPC can still refuse or set a test of competence, and NHS trusts usually ask for a degree.'),
 'CA:ccp': ('maybe','A stronger case','The HCPC assesses your whole training and experience. UK registration has one paramedic level; advanced and critical care roles are set by employers.'),
 'US:emt': ('no','Not eligible','The HCPC registers paramedics only, and EMT or AEMT training is far below the UK standard.'),
 'US:para': ('maybe','Possible, but expect close scrutiny','The HCPC weighs training and experience against its standards. UK paramedics train to degree level, so certificate-trained paramedics have found registration hard; an associate degree with experience helps and a bachelor’s is the strongest case.'),
 'US:cc': ('maybe','Depends on your education','Experience counts, but the HCPC looks at your underlying education too. UK registration has one paramedic level.'),
}

# ---------------- Destination: Ireland (Canada and US origins so far) ----------------
V['ireland'] = {
 'CA:pcp': ('maybe','Paramedic possible, EMT as a fallback','PHECC compares your training with the Irish Paramedic standard, which is now degree-taught. The outcome is pass or fail with no adaptation period, so confirm the level with PHECC before applying.'),
 'CA:acp': ('maybe','Paramedic level first','Advanced Paramedic has no direct entry: PHECC lists Irish Paramedic recognition plus two years’ practice first. An ACP is a stronger case for Paramedic recognition.'),
 'CA:ccp': ('maybe','Paramedic level first','Advanced Paramedic has no direct entry. Apply for Paramedic recognition; your critical care training may help later.'),
 'US:emt': ('maybe','Apply at EMT level','PHECC compares your hours of training and placement with the Irish EMT standard.'),
 'US:para': ('maybe','Paramedic possible, EMT as a fallback','PHECC looks closely at hours of training and clinical placement against the degree-taught Irish Paramedic standard, so a bachelor’s is the strongest case. Outcomes are pass or fail.'),
 'US:cc': ('maybe','Paramedic level first','Advanced Paramedic has no direct entry, so apply at Paramedic.'),
}

def build():
    for slug, d in V.items():
        p = f'countries/{slug}/index.html'
        s = open(p).read()
        data = {k: {'t': t, 'h': h, 'p': para} for k, (t, h, para) in d.items()}
        blob = '<script type="application/json" id="verdicts">' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + '</script>'
        if 'id="verdicts"' in s:
            s = re.sub(r'<script type="application/json" id="verdicts">.*?</script>', lambda m: blob, s, flags=re.S)
        else:
            i = s.find('<div class="situations" id="situations">')
            assert i > 0, slug
            s = s[:i] + blob + s[i:]
        open(p, 'w').write(s)
        print(slug, len(d))

if __name__ == '__main__':
    build()
