import os,json,html
R=os.path.dirname(os.path.abspath(__file__));DT="3 December 2026"
CATS="Legal Documents|Privacy & Security|User Policies|Publisher Policies|Payments & Earnings|Subscriptions & Wallet|Storage & Documents|AI Features|Organizations|Frequently Asked Questions|Contact & Support".split("|")
A="ADMIN REVIEW REQUIRED"
T={"@E@":"Intended model, not a guarantee: 1,000 verified views = $0.10 and 1,000 verified downloads = $0.50. Payment features are not confirmed as live.","@W@":"Intended rules: minimum withdrawal request $5; requests may take up to 14 days; a pending withdrawal must be resolved before another is requested.","@S@":"Intended wallet rules, not yet confirmed as available: 10 free AI requests per day; 5 coins buy 5 AI requests; 20 coins buy 100 MB extra storage; a completed rewarded ad earns 5 coins.","@A@":A,"@P@":"Public documents are only those a user intentionally publishes to MyReader Explore; other people may be able to see them. Do not publish confidential files."}
DATA="""terms-conditions~Terms and Conditions~A~The rules for using MyReader.~Acceptance::By using MyReader you agree to these terms. @A@: legal review before treating as binding.||Accounts and content::You are responsible for your account and for what you upload or publish.||Governing law::@A@: jurisdiction not yet decided.
privacy-policy~Privacy Policy~A~How MyReader handles personal information.~Information collected::Account details (name, email, profile photo), documents, reading activity and sync history. @A@: confirm the full list against the backend.||Providers::The app's storage meter mentions local storage plus Supabase. @A@: confirm all sign-in, storage, AI, analytics and ad providers.||Your choices::See the data access, retention and account deletion pages.
cookie-policy~Cookie Policy~A~How cookies and similar storage are used.~What we use::Browser storage needed for site features such as theme. @A@: confirm cookies, analytics and advertising used by the site and app.
copyright-policy~Copyright and Intellectual Property Policy~A~Who owns content on MyReader.~Your content::You keep ownership of what you upload and must have the right to share it.||Publishing::Only publish content you own or are allowed to distribute.||MyReader materials::The MyReader name, logo and app design belong to their owners.
copyright-complaints~Copyright Complaints and Takedown Procedure~A~How to report content that infringes your rights.~Send a notice::Email amimollc@gmail.com with your contact details, the work concerned, the link to the content and a statement that you are the owner or authorised to act.||Review::We review notices and may remove or disable content while we investigate.||Counter-notice::@A@: define the counter-notice process and timelines.
disclaimer~Disclaimer~A~Important limits on information in MyReader.~General::MyReader and its AI features are provided as is. AI results can contain errors; review them before relying on them.||Earnings::Nothing on this site guarantees earnings or withdrawals.
acceptable-use-policy~Acceptable Use Policy~C~What you may not do on MyReader.~Prohibited use::Illegal content, infringing material, malware, harassment, fraud, fake views or downloads, and attempts to break or overload the service.||Enforcement::Content may be removed and accounts restricted. See the Account Policy.
account-policy~Account Suspension and Termination Policy~C~When accounts may be limited or closed.~Reasons::Breaking the terms, fraud, invalid traffic or legal requirements.||Process::We aim to explain the reason and offer a way to respond. @A@: define notice and appeal process.
community-guidelines~Community Guidelines~C~Keeping MyReader useful and respectful.~Be respectful::No hate, harassment or threats.||Share responsibly::Publish only helpful, lawful documents you have rights to.||Report::Use Report a Problem to flag content.
data-protection~Personal Data Protection Information~B~What personal data we handle and why.~Overview::We use personal data to run accounts, sync and support. @A@: confirm data categories, purposes and legal basis.
account-security~Account and Authentication Security~B~Keeping your account safe.~Your part::Use a strong unique password and never share it.||Our measures::@A@: list the security measures actually implemented.
document-privacy~Document Privacy and Sharing~B~Who can see your documents.~Private::Private documents must be accessible only to you and authorised members. @A@: confirm access controls in the backend.||Public::@P@||Encryption::We make no claim about encryption until it is verified. @A@
public-vs-private~Public versus Private Storage~B~The difference in simple words.~Private::Only you (and organization members you allow) should see it.||Public::@P@
data-retention~Data Retention and Deletion Policy~B~How long data is kept.~Recycle Bin::The app shows a 30-day Recycle Bin for deleted files.||Everything else::@A@: define retention periods and what is deleted from servers and backups.
data-access-correction~User Data Access and Correction~B~Seeing and fixing your data.~Fix details::Update your name and bio on the Profile page.||Requests::Email amimollc@gmail.com. @A@: define request process and timelines.
cookies-tracking~Cookies and Tracking Technologies~B~Cookies, storage and tracking.~Status::@A@: confirm analytics, advertising and tracking tools in use.
third-party-services~Third-Party Services and Integrations~B~Outside services MyReader uses.~Known::Cloud storage and sign-in services, and Google Sign-In if enabled. @A@: list every provider.
ai-data-privacy~AI Data Processing and User Privacy~B~What happens to content sent to AI.~Processing::Text you send to AI is processed to produce a result. @A@: name the AI provider and state retention. No promises are made here.
security-incidents~Security Incident and Breach Information~B~What we do if something goes wrong.~Process::@A@: define incident response and notification process.
become-publisher~Becoming a MyReader Publisher~D~Share documents on Explore.~Overview::Publishers share eligible documents publicly and may earn from verified views and downloads. @E@
publisher-eligibility~Publisher Registration and Eligibility~D~Who can register.~Requirements::A verified account and accepted publisher terms. @A@: define age, country and tax requirements.
publisher-dashboard~Publisher Dashboard Guide~D~Your control centre.~Contents::Published documents, views, downloads, estimated earnings, withdrawals and payment details. Features appear only once live.
publishing-documents~Publishing and Managing Documents~D~Publish, edit or unpublish.~Publishing::Publishing is an intentional action. @P@||Managing::You can update or remove published documents.
document-review~Document Review and Approval~D~Checks before content goes public.~Review::@A@: confirm whether documents are reviewed before or after publishing, and timelines.
publisher-responsibilities~Publisher Responsibilities~D~What publishers must do.~You must::Own or have rights to your content, keep it accurate and lawful, and never fake traffic.
publisher-copyright~Copyright and Ownership~D~Rights for published content.~Ownership::You keep ownership and grant MyReader permission to display and distribute it. @A@: confirm licence wording.
publisher-content-guidelines~Publisher Content Guidelines~D~What may be published.~Allowed::Original notes, study guides, templates and similar useful documents.||Not allowed::Pirated, confidential, harmful or misleading content.
publisher-analytics~Publisher Analytics~D~Reading your stats.~Stats::Views, downloads and estimated earnings. Figures may be adjusted after verification.
views-downloads-calculation~Views and Downloads Calculation~D~How counts are verified.~Verified::Only genuine traffic counts. Repeat, automated or self-generated activity may be excluded. @A@: define exact counting rules.
publisher-earnings~Publisher Earnings~D~Estimated versus approved.~Model::@E@||Balances::Estimated earnings are not withdrawable until approved.
publisher-withdrawals~Withdrawal Requests~D~Asking for payment.~Rules::@W@
publisher-payment-methods~Payment Methods~D~Where payments go.~Methods::@A@: list supported payout methods. Keep payment details accurate.
payment-verification~Payment Verification~D~Checks before paying.~Checks::We may verify identity, traffic and payment details before approving a withdrawal. @A@: define checks.
rejected-payments~Rejected or Delayed Payments~D~Why payments may fail.~Reasons::Invalid traffic, wrong payment details, failed verification or policy breaches.||Delays::Requests may take up to 14 days.
publisher-suspension~Publisher Account Suspension~D~When publishing is restricted.~Reasons::Fraud, invalid traffic, infringement or guideline breaches. See the Account Policy.
publisher-faq~Publisher Frequently Asked Questions~D~Quick answers.~Will I be paid?::Earnings are not guaranteed. @E@||Minimum withdrawal?::@W@
payments/earnings~Earnings~E~How publisher earnings work.~Model::@E@||Estimated vs approved::Estimated earnings can change. Only approved balances can be withdrawn.||Adjustments::Earnings may be adjusted for invalid traffic or fraud.
payments/withdrawals~Withdrawals~E~Requesting and tracking payouts.~Rules::@W@||History::Publishers should see pending and completed payments.||Disputes::Contact amimollc@gmail.com. @A@: define dispute process.
payments/payment-methods~Payment Methods~E~Payout options.~Methods::@A@: list supported methods.||Currency::Currency conversion and provider charges may apply. @A@: confirm.
payments/payment-terms~Payment Terms~E~Terms for payments.~Terms::@E@ @W@||Taxes::@A@: define tax responsibilities.
payments/refunds~Refunds~E~Refunds for purchases.~Purchases::@A@: define refund rules for coins and subscriptions once purchases exist.
free-account~MyReader Free Account~F~What you get for free.~Includes::Reading and editing offline, cloud sync, the tools suite and daily AI use. @A@: confirm free storage amount.
premium-subscriptions~Premium Subscriptions~F~Paid plans.~Status::@A@: confirm if premium exists. Not offered until it works.
free-ai-allowance~Free AI Request Allowance~F~Daily AI use.~Allowance::@S@ @A@: the app currently shows 20 per day, so confirm which is correct.
ai-request-purchases~AI Request Purchases~F~Buying more requests.~Rule::@S@
myreader-coins~MyReader Coins~F~The in-app currency.~Use::@S@ @A@: define expiry and cash value (if any).
rewarded-ads~Rewarded Advertising~F~Earn coins by watching ads.~Rule::@S@ Coins are given only after an ad completes.
storage-upgrades~Storage Upgrades~F~Getting more space.~Rule::@S@
transaction-history~Transaction History~F~Your wallet records.~Contents::Coin earnings, purchases and spending, once the wallet is live.
wallet-balances~Wallet Balances~F~Reading your balance.~Note::@A@: define balance rules and restrictions.
refund-cancellation~Refund and Cancellation Rules~F~Changing your mind.~Rules::@A@: define refund and cancellation rules.
uploading-documents~Uploading Documents~G~Adding files.~Steps::Use the + button in Library, then pick a file.
supported-formats~Supported File Formats~G~What opens.~Formats::DOCX, XLSX, PPTX, PDF, TXT, images and ZIP.
free-storage~Free Storage Allowance~G~Your free space.~Amount::The Profile page shows usage against a limit. @A@: confirm the free allowance.
buy-storage~Purchasing Additional Storage~G~More space.~Rule::@S@
public-documents~Public Documents~G~Shared on Explore.~Rule::@P@
private-documents~Private Documents~G~Only for you.~Rule::Private documents should only be accessible to authorised users and organization members.
sharing-documents~Sharing Documents~G~Share with others.~Options::Use the share button on a document. Anyone with a link may see it. @A@: confirm link behaviour.
downloading-documents~Downloading Documents~G~Saving a copy.~Rule::Export or download from the document menu. Public downloads count after verification.
deleting-documents~Deleting Documents~G~Removing files.~Rule::Deleted files go to the 30-day Recycle Bin. @A@: confirm permanent deletion behaviour.
org-document-management~Organization Document Management~G~Shared team files.~Rule::Organization files are for members only, as set by roles. @A@: confirm.
storage-quotas~Storage Usage and Quotas~G~Understanding limits.~Rule::Usage is shown on your Profile (local plus cloud).
document-library~Document Library~G~Your files in one place.~Overview::The Library lists every file with type, size, pages and offline status.
explore-guide~Explore~G~Free shared documents.~Overview::Explore holds study notes, past papers and templates shared by publishers. @P@
ai-intro~Introduction to MyReader AI~H~AI help in Edit Studio.~Overview::AI helps with documents. Results can contain errors, so review them.
ai-summaries~Summarizing Documents~H~Short versions.~How::Open a document, choose AI and ask for a summary.
ai-explain-text~Explaining Selected Text~H~Understand a passage.~How::Select text and ask AI to explain it.
ai-questions~Asking Questions About Documents~H~Ask your file.~How::Type a question about the open document.
ai-study-notes~Generating Study Notes~H~Notes from a file.~How::Ask AI to turn a document into notes.
ai-revision-questions~Creating Revision Questions~H~Practice questions.~How::Ask AI to write questions from your document.
ai-translation~Translation~H~Change language.~How::Ask AI to translate text. Check important translations.
ai-writing~Writing Assistance~H~Draft and improve.~How::Ask AI to rewrite, shorten or improve text.
ai-spreadsheets~Spreadsheet Assistance~H~Help with sheets.~How::Ask AI for formulas or explanations.
ai-limits~AI Usage Limits~H~Daily caps.~Rule::@S@
ai-privacy~AI Privacy and Data Processing~H~Your content and AI.~Rule::Content you send is processed to answer you. @A@: name provider and state retention.
org-create~Creating an Organization~I~Start a team space.~Status::@A@: confirm organizations are live before promoting them.
org-invite~Inviting Members~I~Add people.~Rule::Admins invite members by email. @A@: confirm flow.
org-admins~Organization Administrators~I~Who manages.~Rule::Administrators manage members, roles and files.
org-roles~Member Roles and Permissions~I~What each role can do.~Roles::@A@: list the real roles and permissions.
org-documents~Managing Organization Documents~I~Team files.~Rule::Permissions follow roles.
org-security~Organization Security~I~Protecting team data.~Rule::Only authorised members should access files. @A@: describe real controls.
org-leave~Leaving an Organization~I~Exit a team.~Rule::@A@: define what happens to your files.
org-remove-members~Removing Members~I~Admin action.~Rule::Admins can remove members. @A@: confirm access removal.
org-activity~Organization Activity History~I~What is logged.~Rule::@A@: confirm what activity is recorded.
faq~Frequently Asked Questions~J~Common questions.~Does MyReader work offline?::Yes. Offline documents open and edit without internet.||Are earnings guaranteed?::No. @E@||Can others see my documents?::Only if you publish them. @P@
create-account~Creating a MyReader Account~K~Sign up.~Steps::Create an account with email or Google, then verify.
email-verification~Email Verification~K~Confirm your email.~Steps::Open the link we email you. @A@: confirm flow.
google-signin~Google Sign-In~K~Use Google.~Status::@A@: confirm Google Sign-In is enabled.
password-recovery~Password Recovery~K~Forgot password.~Steps::Use the reset option on the login screen.
update-account~Updating Account Information~K~Change details.~Steps::Open Profile and tap Edit Profile & Bio.
manage-security~Managing Account Security~K~Stay safe.~Tips::Use a strong password and sign out of shared devices.
delete-account~Deleting an Account~K~Closing your account.~Process::Email amimollc@gmail.com. @A@: define in-app deletion and what is erased.
report-problem~Reporting a Problem~K~Tell us about issues.~How::Email amimollc@gmail.com with your device and what happened.
submit-feedback~Submitting Feedback~K~Share ideas.~How::Email amimostudio410@gmail.com.
about-myreader~About MyReader~K~What MyReader is.~About::MyReader is an offline-first app to read, create, scan and manage documents.
about-amimo-llc~About Amimo LLC~K~The team behind MyReader.~About::@A@: add verified company details. None are invented here."""
P=[]
for l in DATA.split("\n"):
  s,t,c,i,b=l.split("~",4);P.append(dict(slug=s,title=t,cat="ABCDEFGHIJK".index(c),intro=i,secs=[x.split("::",1) for x in b.split("||")]))
E=lambda x:html.escape(x).replace(A,"<mark>"+A+"</mark>")
def tx(x):
  for k,v in T.items():x=x.replace(k,v)
  return x
URL=lambda s:s+".html"
HEAD='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#0a84ff"><title>%s</title><meta name="description" content="%s"><link rel="stylesheet" href="%sstyle.css"></head><body>'
def tail(b):return f'<script src="{b}help-data.js"></script><script src="{b}help.js" data-base="{b}"></script><script src="{b}script.js" data-base="{b}"></script></body></html>'
def side(b,cur):
  o=f'<details id="bd"><summary>Browse help</summary><input data-s="r1" placeholder="Search help" aria-label="Search help"><div class="sr" id="r1"></div>'
  for i,n in enumerate(CATS):o+=f'<p style="margin-top:10px"><a href="{b}cat-{i}.html"><b{" style=color:var(--tx)" if i==cur else ""}>{E(n)}</b></a></p>'
  return o+'</details>'
def shell(slug,title,cat,body,intro):
  b="../" if "/" in slug else ""
  cr=f'<nav class="crumb" aria-label="Breadcrumb"><a href="{b}index.html">Home</a> › <a href="{b}help.html">Help Centre</a>'+(f' › <a href="{b}cat-{cat}.html">{E(CATS[cat])}</a>' if cat is not None else "")+f' › {E(title)}</nav>'
  return HEAD%(E(title)+" – MyReader Help",E(intro),b)+f'<div class="w">{cr}<div class="dl"><aside>{side(b,cat)}</aside><main>{body}</main></div></div>'+tail(b)
def w(slug,h):
  p=os.path.join(R,slug+".html");os.makedirs(os.path.dirname(p),exist_ok=True);open(p,"w",encoding="utf-8").write(h)
def card(b,p):return f'<a class="card" href="{b}{URL(p["slug"])}" style="display:block;color:var(--tx)"><h3 style="font-size:17px">{E(p["title"])}</h3><p style="font-size:15px">{E(p["intro"])}</p></a>'
for n,p in enumerate(P):
  cat=p["cat"];b="../" if "/" in p["slug"] else ""
  S=[(h,tx(t)) for h,t in p["secs"]]
  if cat in(0,2):S+=[("Definitions","“MyReader”, “we” and “us” mean the MyReader service by Amimo Studio / Amimo LLC (%s: confirm legal entity). “You” means the person using it."%A),("Your responsibilities","Use MyReader lawfully, keep your login secure and only upload content you have the right to use."),("Our responsibilities","We aim to run the service with reasonable care and handle reports and requests as described here."),("Limitations","The service is provided as is as far as the law allows. %s: legal review of liability wording."%A),("Changes","We may update this page. The last updated date shows the latest change.")]
  S.append(("Contact","Email amimollc@gmail.com or amimostudio410@gmail.com."))
  note={0:"Draft for legal review. Not yet a binding agreement.",2:"Draft for legal review. Not yet a binding agreement.",3:"Intended rules. Features may not be live yet. Nothing here guarantees earnings or payment.",4:"Intended rules. Features may not be live yet. Nothing here guarantees earnings or payment.",5:"Intended rules. Features may not be live yet."}.get(cat)
  bd=f'<article class="art"><h1>{E(p["title"])}</h1><p class="meta">Last updated: {DT} · Effective date: <mark>{A}</mark></p><p>{E(p["intro"])}</p>'
  if note:bd+=f'<div class="note">{note}</div>'
  bd+='<details class="toc" open><summary>On this page</summary><ol></ol></details>'
  for i,(h,t) in enumerate(S,1):bd+=f'<h2>{i}. {E(h)}</h2><p>{E(t)}</p>'
  rel=[q for q in P if q["cat"]==cat and q is not p];rel=(rel[n%len(rel):]+rel[:n%len(rel)])[:3] if rel else []
  bd+='</article>'+(f'<h2 style="margin-top:28px">Related articles</h2><div class="grid">'+"".join(card(b,q) for q in rel)+'</div>' if rel else "")
  w(p["slug"],shell(p["slug"],p["title"],cat,bd,p["intro"]))
def listing(slug,title,cat,intro):
  items=[q for q in P if q["cat"]==cat]
  w(slug,shell(slug,title,cat,f'<h1>{E(title)}</h1><p class="mu">{E(intro)}</p><div class="grid">'+"".join(card("",q) for q in items)+'</div>',intro))
for i,n in enumerate(CATS):listing(f"cat-{i}",n,i,f"All {n} articles.")
listing("publisher-centre","Publisher Centre",3,"Everything about publishing on MyReader. Earnings are intended, not guaranteed.")
F=lambda s:[q for q in P if q["slug"]==s][0]
feat=["terms-conditions","privacy-policy","publisher-earnings","document-privacy","free-ai-allowance","faq"]
cards="".join(f'<a class="card" href="cat-{i}.html" style="display:block;color:var(--tx)"><h3 style="font-size:17px">{E(n)}</h3><p style="font-size:14px">{sum(1 for q in P if q["cat"]==i)} articles</p></a>' for i,n in enumerate(CATS))
body=f'<h1>MyReader Help &amp; Legal Centre</h1><p class="mu">Policies, guides and publisher documentation. Draft documents are marked for admin and legal review.</p><input data-s="r2" data-q="1" placeholder="Search documentation" aria-label="Search documentation" style="width:100%;margin-top:14px"><div class="sr" id="r2"></div><h2 style="margin-top:28px">Categories</h2><div class="grid">{cards}</div><h2 style="margin-top:28px">Featured articles</h2><div class="grid">'+"".join(card("",F(s)) for s in feat)+f'</div><h2 style="margin-top:28px">Recently updated</h2><div class="grid">'+"".join(card("",q) for q in P[:3]+P[-3:])+f'</div><p class="meta" style="margin-top:12px">All documents last updated {DT}.</p>'
w("help",shell("help","Help & Legal Centre",None,body,"MyReader help and legal documentation."))
open(os.path.join(R,"help-data.js"),"w").write("const HELP="+json.dumps([[URL(p["slug"]),p["title"],CATS[p["cat"]],p["intro"]+" "+" ".join(t for h,t in p["secs"])[:160]] for p in P]+[["cat-%d.html"%i,n,"Category",""] for i,n in enumerate(CATS)],ensure_ascii=False)+";")
print(len(P)+13,"pages")
