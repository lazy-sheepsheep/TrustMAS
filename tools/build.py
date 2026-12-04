"""Regenerate the English pages and legacy redirects from the workshop proposal data."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE = 'Secure and Verifiable Distributed Trust for Multi-Agent Systems'
PAGES = dict(index='Home', **{'call-for-papers':'Call for Papers', 'organizing-committee':'Organizing Committee', 'technical-program-committee':'Technical Program Committee', 'keynote-speakers':'Keynote Speakers', 'program':'Program', 'registration':'Registration', 'contact':'Contact'})
DATES = [('Paper submission', '2 March 2027', '02 MAR'), ('Author notification', '26 April 2027', '26 APR'), ('Camera-ready submission', '7 May 2027', '07 MAY'), ('Workshop day', '13 July 2027', '13 JUL')]
CHAIRS = {
    'General Chairs': [('Liehuang Zhu','Beijing Institute of Technology'), ('Yan Zhang','University of Electronic Science and Technology of China'), ('Bin Xiao','The Hong Kong Polytechnic University')],
    'Program Chairs': [('Ran He','Minzu University of China'), ('Debiao He','Wuhan University'), ('Wei Wang', 'Xi’an Jiaotong University')],
    'Organizing Chairs': [('Yajie Wang','Beijing Institute of Technology'), ('Xiangyun Tang','Minzu University of China'), ('Qing Fan','North China Electric Power University'), ('Yijing Lin','Beijing University of Posts and Telecommunications')],
    'Publication Chairs': [('Tianqing Zhu','City University of Macau'), ('Li Duan','Beijing Jiaotong University'), ('Yizhong Liu','Beihang University')],
    'Publicity Chairs': [('Zhipeng Gao','Beijing University of Posts and Telecommunications'), ('Cong Peng','Wuhan University'), ('Chao Li','Beijing Jiaotong University')],
}
TOPICS = '''Security models and trust architectures for multi-agent systems
Verifiable interaction, coordination, and accountability among agents
Byzantine fault tolerance and adversarial agent behavior
Incentive mechanisms and game-theoretic trust analysis for agents
Decentralized identity and verifiable credentials for agents
Secure coordination infrastructures for autonomous agents
Blockchain-based trust mechanisms for agent interaction
Cross-domain and cross-system trust bridging for agents
Privacy-preserving collaboration and information sharing among agents
Zero-knowledge proofs and verifiable computation for agent behaviors
Trusted execution and runtime verification for agent systems
Integration of multi-agent systems with Web3 and decentralized services
Measurement, benchmarking, and evaluation of agent trust mechanisms'''.splitlines()
AGENDA = [('13:30–13:35','Opening remarks','Liehuang Zhu'),('13:35–14:00','Invited Talk I','Yan Zhang'),('14:00–14:50','Paper Session I','Authors of accepted papers'),('14:50–15:15','Invited Talk II','Bin Xiao'),('15:15–15:25','Coffee break','—'),('15:25–16:15','Paper Session II','Authors of accepted papers'),('16:15–16:25','Invited Talk III','Ran He'),('16:25–17:25','Paper Session III','Authors of accepted papers'),('17:25–17:30','Summary and closing remarks','Liehuang Zhu')]
SPEAKERS = [(CHAIRS['General Chairs'][1], 'yan-zhang.png', 'His research spans next-generation wireless networks, including 6G, and green and secure cyber-physical systems.'), (CHAIRS['General Chairs'][2], 'bin-xiao.png', 'His research covers AI security and privacy, data privacy, Web3, and blockchain systems.'), (CHAIRS['Program Chairs'][0], 'ran-he.png', 'His research focuses on information-theoretic learning, pattern recognition, and computer vision.')]


def link(key, text=None, current=None):
    state = ' aria-current="page"' if current == key else ''
    return f'<a href="{key}.html"{state}>{escape(text or PAGES[key])}</a>'


def navigation(current):
    def group(label, keys):
        style = ' class="selected"' if current in keys else ''
        return f'<details><summary{style}>{label}</summary><div class="drop">' + ''.join(link(key, current=current) for key in keys) + '</div></details>'
    return ''.join([link('index', current=current), link('call-for-papers', current=current), group('Committees', ['organizing-committee','technical-program-committee']), group('Program', ['program','keynote-speakers']), link('registration', current=current), link('contact', current=current)])


def table(caption, headers, rows):
    columns = ''.join(f'<th scope="col">{escape(name)}</th>' for name in headers)
    body = ''.join('<tr>'+''.join(f'<td>{escape(str(cell))}</td>' for cell in row)+'</tr>' for row in rows)
    return f'<div class="table-responsive"><table class="table"><caption>{caption}</caption><thead><tr>{columns}</tr></thead><tbody>{body}</tbody></table></div>'


def note(text):
    return f'<p class="note">{text}</p>'


def home():
    milestones = ''.join(f'<div class="deadline"><b>{short}</b><span>{name}</span></div>' for name, date, short in DATES)
    return f'''<section class="hero"><div class="frame hero-inner"><div><div class="kicker">Research workshop &nbsp; / &nbsp; TrustMAS 2027</div><h1>{TITLE}</h1></div><img src="assets/images/network.svg" alt="Illustration of agents linked in a distributed trust network"></div></section>
<div class="frame layout"><section><p class="eyebrow">01 &nbsp; Overview</p><h2>About the workshop</h2><p class="lead-copy">How can autonomous agents work together when no single authority is trusted by all of them?</p><p>TrustMAS brings together research on distributed systems, cryptography, and agent security. Its focus is on mechanisms that let agents verify shared state, hold one another accountable, and coordinate across trust boundaries.</p><p>The proposal for ACM ASIACCS 2027 describes a half-day, single-track workshop with three invited talks and three paper sessions.</p><p class="more">{link('call-for-papers','Explore the call for papers →')}</p></section><aside class="aside"><p class="eyebrow">02 &nbsp; Timeline</p><h2>Important dates</h2>{milestones}<p class="mt-3 mb-0"><a href="call-for-papers.html#important-dates">Deadline details →</a></p></aside></div>'''


def contents():
    topics = ''.join(f'<li>{topic}</li>' for topic in TOPICS)
    chairs = ''.join(f'<h2>{role}</h2>'+table(f'Proposed {role.lower()}', ['Name','Affiliation'], members) for role, members in CHAIRS.items())
    speakers = ''.join(f'<article class="speaker"><img src="assets/images/{photo}" alt="{name}"><div><p class="eyebrow">Invited talk {number}</p><h2>{name}</h2><p>{affiliation} · IEEE Fellow</p><p>{bio}</p><p><strong>Talk title:</strong> To be announced.</p></div></article>' for number, ((name, affiliation), photo, bio) in enumerate(SPEAKERS, 1))
    return {
        'call-for-papers': (
            f'<p class="lead-copy">TrustMAS invites original full papers on how autonomous agents establish, verify, and maintain trust in open environments.</p><p>We welcome formal security models, system architectures, and engineering methods for accountable interaction across administrative and organizational boundaries.</p><h2>Topics of interest</h2><ul class="spaced-list">{topics}</ul><h2>Review and publication</h2><p>Submissions will be evaluated for technical quality, relevance, and clarity. The proposal plans a separate TrustMAS proceedings volume in the ACM Digital Library, subject to workshop approval and publication arrangements.</p>'
            + '<h2 id="submission">Submission Guidelines</h2>'
            + note('Submission portal: not yet announced. The proposal specifies that a link will be released after workshop approval.')+'<h3>Preparing your manuscript</h3><ul class="spaced-list"><li>Submit a full paper electronically; abstracts alone will not be considered.</li><li>Submit original work that has not been published and is not under review elsewhere.</li><li>Use the latest ACM <code class="template-name">sigconf</code> template.</li><li>The final camera-ready paper must not exceed 12 pages in total.</li></ul><h3>Peer review</h3><p>Reviewers will assess technical quality, relevance to TrustMAS, and clarity. The Program Chairs will coordinate expert reviews and handle conflicts of interest.</p>'
            + '<h2 id="important-dates">Important Dates</h2>'
            + note('Proposed timeline. Author deadlines use Anywhere on Earth (AoE, UTC−12); the workshop day follows Macau local time.')+table('TrustMAS 2027 milestones', ['Milestone','Proposed date','Time basis'], [(name,date,'Macau local time' if name=='Workshop day' else 'AoE') for name,date,short in DATES])
        ),
        'organizing-committee':'<p>Roles and institutional affiliations are listed as given in the workshop proposal.</p>'+chairs,
        'technical-program-committee':note('Committee roster: to be announced.')+'<h2>Review coordination</h2><p>The Program Chairs will select reviewers with relevant expertise and manage conflicts of interest.</p>'+link('organizing-committee','View the proposed chairs →'),
        'keynote-speakers':'<p class="lead-copy">The proposal lists three invited speakers.</p>'+speakers,
        'program':'<p class="lead-copy">A half-day, single-track program on 13 July 2027, chaired throughout by Liehuang Zhu.</p>'+table('Tentative agenda · Macau local time (UTC+8)', ['Time','Session','Speaker / participants'], AGENDA)+'<p>Each paper session is planned to feature two papers with time for questions and joint discussion. Paper titles and presenting authors are to be announced.</p>',
        'registration':note('Registration is not yet announced.')+'<h2>Attending in Macau</h2><p>The proposed workshop takes place on the afternoon of 13 July 2027 in Macau. The building, room, and check-in instructions are to be confirmed.</p>'+link('program','View the tentative program →'),
        'contact':note('Workshop contact email: to be announced.')+f'<h2>Workshop enquiries</h2><p>For responsibilities and affiliations, see the {link("organizing-committee")}. Submission requirements and attendance information are provided separately.</p><p><a href="call-for-papers.html#submission">Submission</a> &nbsp;·&nbsp; {link("registration")}</p>',
    }


def build():
    pages = contents()
    for key, label in PAGES.items():
        main = home() if key=='index' else f'<section class="pagehead"><div class="frame"><div class="kicker">TrustMAS 2027 &nbsp; / &nbsp; Workshop information</div><h1>{label}</h1></div></section><div class="frame"><div class="content">{pages[key]}</div></div>'
        output = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{label} | TrustMAS 2027</title><meta name="description" content="{label} for the proposed TrustMAS 2027 workshop on secure and verifiable distributed trust for multi-agent systems."><link rel="icon" href="assets/images/mark.svg"><link rel="stylesheet" href="assets/vendor/bootstrap/bootstrap.min.css"><link rel="stylesheet" href="assets/css/site.css"><script defer src="assets/js/site.js"></script></head>
<body><a class="skip" href="#main">Skip to content</a><header><div class="frame mast"><a class="brand" href="index.html" aria-label="TrustMAS 2027 home"><img src="assets/images/mark.svg" alt=""><span class="brand-copy"><span class="brand-name">TrustMAS 2027</span><span class="brand-event"><time datetime="2027-07-13">13 July 2027</time> · Macau</span></span></a><span class="kicker">ACM ASIACCS 2027<br>Workshop proposal</span></div><nav aria-label="Primary"><div class="frame navline">{navigation(key)}</div></nav></header>
<main id="main" tabindex="-1">{main}</main><footer><div class="frame foot"><span><strong>TrustMAS 2027</strong> &nbsp; / &nbsp; Workshop proposal · Macau</span><span>{link('contact')} &nbsp; · &nbsp; {link('index','Workshop home')}</span></div></footer></body></html>'''
        (ROOT/f'{key}.html').write_text(output+'\n', encoding='utf-8')

    for section in ('important-dates', 'submission'):
        target = f'call-for-papers.html#{section}'
        redirect = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Call for Papers | TrustMAS 2027</title>
<meta http-equiv="refresh" content="0; url={target}"></head>
<body><p><a href="{target}">Continue to Call for Papers</a></p></body></html>'''
        (ROOT/f'{section}.html').write_text(redirect+'\n', encoding='utf-8')


if __name__ == '__main__':
    build()
