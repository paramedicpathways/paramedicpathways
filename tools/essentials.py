import re,sys
def fact(l,t): return f'<div class="fact"><span class="label">{l}</span><span>{t}</span></div>'
NEW={
'australia':[
 ('Regulator','The Paramedicine Board of Australia, run with the Australian Health Practitioner Regulation Agency (Ahpra). One national registration covers every state.'),
 ('Who registers','Anyone working as, or calling themselves, a paramedic. Patient transport officers, EMTs and volunteers do not register.'),
 ('Training','A three-year paramedicine degree, then a paid graduate (intern) year with a state ambulance service.'),
 ('Employers','Eight state and territory ambulance services, each hiring separately, plus private, event and mining providers.'),
 ('Levels','Paramedic, then intensive care paramedic after postgraduate study, with extended care and flight roles in some states.'),
 ('From overseas','About 70 UK degrees and a few others register directly; New Zealand paramedics use Trans-Tasman recognition; everyone else is assessed first.'),
 ('Visas','Paramedics are on the Core Skills Occupation List for employer sponsorship. UK, Irish and Canadian under-36s can use a working holiday visa.'),
 ('Pay','Base salaries of about AUD 73,000 to 108,000 by state, and much more with shift penalties.'),
],
'canada':[
 ('Regulators','No national regulator: each province licenses paramedics, through a college or the provincial health ministry.'),
 ('Levels','Emergency Medical Responder (EMR), Primary Care Paramedic (PCP), Advanced Care Paramedic (ACP) and Critical Care Paramedic (CCP).'),
 ('Training','PCP takes one to three years depending on the province; ACP is a further one to two years after working as a PCP.'),
 ('From overseas','The Canadian Organization of Paramedic Regulators (COPR) assesses for most provinces. Degree paramedics from the UK, Ireland, Australia, New Zealand and the US usually start at PCP.'),
 ('Own process','BC, Ontario, Quebec and New Brunswick assess overseas paramedics themselves rather than through COPR.'),
 ('Employers','Mostly public services: BC Emergency Health Services, Alberta’s EHS, Ontario’s municipal services, and provincial or contracted services elsewhere.'),
 ('Visas','Paramedics are on Express Entry’s healthcare list and BC’s nominee list. UK, Irish, Australian and New Zealand under-36s can get a working holiday permit.'),
 ('Pay','About CAD 30 to 55 an hour for a PCP, depending on province and service.'),
],
'united-kingdom':[
 ('Regulator','The Health and Care Professions Council (HCPC) keeps one register for the whole UK. “Paramedic” is a protected title.'),
 ('Professional body','The Royal College of Paramedics; membership is optional. The main unions are UNISON, GMB and Unite.'),
 ('Training','A three-year BSc in Paramedic Science, or a paid degree apprenticeship with an ambulance trust.'),
 ('Employers','National Health Service (NHS) ambulance services: ten trusts in England plus one each in Scotland, Wales and Northern Ireland. Also GP surgeries, urgent care and air ambulance charities.'),
 ('First jobs','Newly qualified paramedics (NQPs) start on band 5 for up to two years. Entry-level posts are scarce at the moment.'),
 ('Pay','NHS Agenda for Change: band 5 starts at £32,073 and band 6 tops out at £48,117 (2026/27), plus unsocial hours.'),
 ('From overseas','The HCPC international route, judged case by case. The median wait for a first decision was about three months in 2026.'),
 ('Visas','The Health and Care Worker visa with a sponsoring employer. Youth Mobility for Australian, Canadian and New Zealand under-36s. Irish citizens need no visa.'),
],
'new-zealand':[
 ('Regulator','Te Kaunihera Manapou, the Paramedic Council, since 2021. You need registration plus an annual practising certificate.'),
 ('Training','A Bachelor of Health Science in Paramedicine at AUT or Whitireia.'),
 ('Employers','Hato Hone St John (about 90% of the population) and Wellington Free Ambulance (Wellington region), plus air ambulance operators.'),
 ('Levels','EMT (not registered), paramedic, then Council endorsements for critical care and extended care paramedics.'),
 ('Authority to practise','Your employer’s medical director grants an authority to practise (ATP) at your level under the national clinical guidelines.'),
 ('From overseas','Australian-registered paramedics use Trans-Tasman recognition. Everyone else is assessed case by case: NZ$1,500 and at least eight weeks.'),
 ('Visas','Paramedic is on Tier 1 of the Green List, a direct route to residence. Australians need no visa.'),
 ('Size','About 2,860 registered paramedics (November 2026).'),
],
'united-states':[
 ('Certification','The National Registry of Emergency Medical Technicians (NREMT) exam. Most states require it, but it is not a licence.'),
 ('Licence','Each state’s EMS office issues the licence, with its own rules, fees and background checks.'),
 ('Levels','Emergency Medical Responder (EMR), Emergency Medical Technician (EMT), Advanced EMT (AEMT) and Paramedic.'),
 ('Training','EMT is a short course. Paramedic is usually a one- to two-year certificate or associate degree from a CAAHEP-accredited programme.'),
 ('Employers','Fire departments, private ambulance companies and municipal “third-service” EMS agencies.'),
 ('From overseas','No mutual recognition: an assessment (the MSU Billings track), then the NREMT exam and a state licence.'),
 ('Visas','No paramedic visa. Most routes need an employer to sponsor a green card; Australians can use the E-3.'),
 ('Pay','Median about US$60,600 for paramedics and US$44,470 for EMTs (Bureau of Labor Statistics, May 2025).'),
],
}
# old labels to drop entirely because the same detail is already elsewhere on the page
DROP={
'australia':{'Regulator','Registration','Qualified means','Employers','Overseas applicants','Who must register','English language (Board standard)','Competency assessment (if your qualification is not equivalent)','Trans-Tasman route'},
'canada':{'Regulators','Levels','Immigration','Right to work','Streamlined routes','This page covers','COPR fees (CAD)','Working holiday (IEC)'},
'united-kingdom':{'Regulator','Register','Main employers','Routes in','After qualifying','Right to work','Protected title','Pay system','Working out how long it takes'},
'new-zealand':{'Regulator','Registration','Entry for new graduates','Main employers','Size of the register','Scope of practice','Fees (notice effective 1 April 2025)'},
'united-states':{'National certification','Licence','Levels','Programmes','Overseas applicants','Right to work'},
}
for slug,facts in NEW.items():
    p=f'countries/{slug}/index.html'; s=open(p).read()
    i=s.find('id="essentials"'); a=s.find('<div class="facts">',i); 
    # find end of facts div by matching
    depth=0; k=a
    for m in re.finditer(r'<div\b|</div>',s[a:]):
        depth+= 1 if m.group(0)=='<div' else -1
        if depth==0: b=a+m.end(); break
    old=re.findall(r'<div class="fact"><span class="label">(.*?)</span><span>(.*?)</span></div>',s[a:b],re.S)
    keep=[(l,t) for l,t in old if l not in DROP[slug]]
    html='<div class="facts">'+''.join(fact(l,t) for l,t in facts)+'</div>'
    if keep:
        html+='<details class="morefacts"><summary>More detail</summary><div class="facts">'+''.join(fact(l,t) for l,t in keep)+'</div></details>'
    s=s[:a]+html+s[b:]
    open(p,'w').write(s)
    print(slug,'kept in details:',[l for l,t in keep])
