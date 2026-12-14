# YLD-SITE SITE-47 (Ben's word, 2026-12-12): the Privacy Policy and the Terms of Service, one source for the site's two
# pages (and, on Ben's token, the app's copy in yield-app's src/screens/legal/legalContent.ts, word for word).
# The one source of getyield.io's Privacy Policy and Terms, and of the app's copy.
#
# Markup inside a string: [words](href) is a link, **words** is bold. Nothing else.
# Every internal link is a clean root path (/privacy, /terms, /privacy#s7); every address is a mailto link.
# A section is (toc title, heading, blocks); a block is ('p', text), ('h3', text) or ('ul', [items]).

UPDATED = 'December 2026'  # one date for both pages

PRIVACY_SUMMARY = (
    'Yield is operated by Yield LLC ("Yield", "we", "us"). We collect what Yield needs to run the features you use. '
    '**We never receive your card number, your CVV, your PIN or the password you use with your card issuer, and the '
    'connection to your cards is read only.** We do not sell your data. Receipt forwarding is off until you turn it on. '
    'You can delete everything from inside the app.'
)

PRIVACY = [
    ('What we collect', 'What we collect', [
        ('h3', 'Account data'),
        ('ul', [
            'Your email address and how you sign in: with Apple, or with an email address and password.',
            'A push notification token for your device, so that alerts can reach your phone.',
            'Which version of the Terms and of this policy you accepted, and when.',
        ]),
        ('h3', 'Card data, through Plaid'),
        ('ul', [
            'You connect credit card accounts only.',
            'For each card you connect, we receive and store its account details, such as balances, credit limit, '
            'statement and payment amounts and dates, and interest rates and charges, and its transactions.',
            "We store your card issuer's name and the identifiers Plaid gives your connection.",
            'We do not receive your card number, CVV, PIN or the password you use with your card issuer. You sign in to '
            'your card issuer inside Plaid, never inside Yield.',
        ]),
        ('h3', 'Receipts, only if you turn on receipt forwarding'),
        ('ul', [
            'Receipt forwarding is off until you turn it on, and you can stop at any time.',
            'When it is on, you get a private forwarding address, and we receive the whole of each email you forward to it.',
            'We only see emails you forward yourself. We do not connect to or read any mailbox.',
        ]),
        ('h3', 'What you do in Yield'),
        ('ul', [
            'Benefits you have used and credits that have posted.',
            'Products and prices you ask Yield to watch, and the items and prices on receipts you forward.',
            'Bills Yield finds in your transactions, and what you tell us about them.',
            'Payment planning details you give us, such as your paydays and what you plan to pay.',
            'Answers you give in the app, such as how you use your points.',
            'An address you ask Yield to check for internet or phone plans, and its location.',
            'Your time zone, and your notification and data use choices.',
        ]),
        ('h3', 'App usage and diagnostics'),
        ('ul', [
            'Which screens and features you use, your device model, operating system and app version, and error reports '
            'when something goes wrong. These are linked to your account.',
        ]),
    ]),
    ('This website', 'This website', [
        ('p', 'getyield.io is the website for the app.'),
        ('ul', [
            'It sets no cookies and uses no advertising or analytics trackers.',
            'If you ask us to tell you when Yield is in the App Store, we keep the email address you give us for that one '
            'purpose. We send one email when Yield is available, and then we delete the address. Our email delivery '
            'provider stores the address and sends that email for us. To have it deleted sooner, email '
            '[privacy@getyield.io](mailto:privacy@getyield.io).',
            'If you email us, we receive what you send and use it to reply.',
            'Our hosting provider keeps standard server logs, including IP address and browser type, for security and '
            'reliability.',
            'Apart from these, the website collects no personal information.',
        ]),
    ]),
    ('How we use it', 'How we use your data', [
        ('ul', [
            'Match your transactions to your card benefits, and confirm when a credit posts.',
            'Remind you before a benefit or credit expires.',
            'Find bills that could go on a card whose benefits cover them, and tell you when one of your own recurring '
            'bills goes up.',
            'Watch the prices of products you track or buy again, and tell you when a price falls or a refund window is '
            'open.',
            "Compare your spending with the earning rates of your cards, and of cards you don't hold.",
            'Show what your card accounts are likely to report, and when, and help you plan payments.',
            'Look up the plans and providers at an address you ask Yield to check.',
            'Remember answers you give in the app, and keep more detail about each purchase.',
            "Send the notifications you choose, including a push when a card's annual fee posts.",
            'Understand how the app is used, find and fix errors, and keep the service secure.',
        ]),
        ('p', 'You can turn off the annual fee push, remembered answers, purchase detail, price watching and card '
              'comparisons at any time in Settings. Turning one off stops it, and for remembered answers, purchase detail '
              'and price watching Yield also deletes what it stored only for that use.'),
        ('p', 'We do not use your personal data to build marketing demonstrations. See section 9.'),
    ]),
    ('AI processing', 'AI processing', [
        ('p', 'Some features use a third-party AI provider to read your purchases and the receipts you forward. This '
              'happens only if you allow it in the app, and you can stop it at any time in Settings. The provider '
              'processes this data for us and does not train its models on it.'),
    ]),
    ('Who we share with', 'Who we share with', [
        ('ul', [
            'We do not sell your data, and we do not share it with advertisers.',
            'We share data only with the service providers that run Yield for us, and only what each one needs.',
        ]),
        ('h3', 'Our service providers'),
        ('ul', [
            'Plaid, to connect your credit card accounts. What Plaid holds is covered by '
            "[Plaid's own privacy policy](https://plaid.com/legal/#end-user-privacy-policy).",
            'Apple, if you sign in with Apple.',
            'Hosting, to store your data and run the service.',
            'Email delivery, to receive the receipts you forward and to send the email you ask for on this website.',
            'Notifications, to deliver alerts to your phone.',
            'Analytics and error reporting, to understand how the app is used and to find errors.',
            'Address lookup, to find the location of an address you ask Yield to check, and the plans and providers '
            'there.',
            'A third-party AI provider, if you allow it, as section 4 describes.',
        ]),
        ('p', 'We may disclose data where the law requires it, or where needed to protect the rights, safety or property '
              'of Yield or another person. If Yield is merged, acquired or sells its assets, your data may be transferred '
              'as part of that transaction, subject to this policy.'),
    ]),
    ('Storage and security', 'Storage and security', [
        ('ul', [
            'Your data is encrypted in storage and in transit.',
            'If you sign in with a password, it is never stored in readable form.',
            'If you sign in with Apple, we never see your Apple password.',
            'Each account can reach only its own data.',
            'The keys that connect Yield to your card accounts are held on our servers, never in the app.',
        ]),
        ('p', 'No service can promise perfect security. We design Yield so that your card numbers and the passwords you '
              'use with your card issuers never reach us.'),
    ]),
    ('Retention and deletion', 'Retention and deletion', [
        ('ul', [
            'We keep your data while your account is open.',
            'You can delete your account in the app: Settings, then Delete my account.',
            'Before deleting, we ask you to sign in again, to confirm it is you.',
            'Deletion happens at once. Your cards, history, receipts, card connections and the account itself are '
            'removed during the request.',
            "We ask Plaid to remove each of your card connections, which ends Yield's access to those accounts. Plaid "
            'keeps its own records under its own privacy policy.',
            'You get a reference number for the deletion, and it tells you plainly if any step did not finish.',
            'Receipts you forward are kept until you delete your account. To clear them sooner, email '
            '[privacy@getyield.io](mailto:privacy@getyield.io).',
        ]),
        ('h3', 'What may remain after a deletion'),
        ('ul', [
            'An anonymous record that a deletion happened: its reference number, its outcome and the month.',
            'Error logs, and usage and error reports already sent to our analytics provider. They are not linked to any '
            'account we can identify.',
            'Information that does not identify you.',
        ]),
        ('p', 'If a deletion does not finish, or you want to dispute one, email '
              '[privacy@getyield.io](mailto:privacy@getyield.io).'),
    ]),
    ('Your rights', 'Your rights', [
        ('ul', [
            'Access · request a copy of your data.',
            'Correction · request correction of inaccurate data.',
            'Deletion · delete your account and data, in the app or by contacting us.',
            'Portability · request your data in a machine readable format.',
            'Objection · ask us to stop a particular use, including turning receipt forwarding off.',
        ]),
        ('p', 'To exercise any of these, email [privacy@getyield.io](mailto:privacy@getyield.io). Depending on where you '
              'live you may have additional rights under state law, including the right not to be discriminated against '
              'for exercising them. We do not sell or share personal information for cross context behavioral '
              'advertising.'),
    ]),
    ('Marketing and demonstrations', 'Marketing and demonstrations', [
        ('p', 'Our website and marketing show animated demonstrations of how Yield works, and product screens containing '
              'merchants, prices, deadlines and dollar amounts.'),
        ('ul', [
            "These are built from sample and seeded data. They are not drawn from any customer's account.",
            'We do not use your personal data, your transactions, your receipts or your account figures to create '
            'marketing material.',
            'Demonstrations are illustrative of how the service presents information and what it pursues. They are not a '
            'guarantee of outcomes. The [Terms of Service](/terms#s10) set this out in full.',
            'If we ever want to feature a real customer outcome, we will ask that customer for permission first and '
            'identify it as a real result.',
        ]),
    ]),
    ('Children', 'Children', [
        ('ul', [
            'Yield is not intended for anyone under 18.',
            'We do not knowingly collect data from minors.',
            'If you believe a minor has given us data, email [privacy@getyield.io](mailto:privacy@getyield.io) and we '
            'will delete it.',
        ]),
    ]),
    ('Changes', 'Changes', [
        ('p', 'We may update this policy. If we change it materially, we will tell you in the app and ask you to accept '
              'the updated version. Until you accept it, the version you last accepted applies to you, and the features '
              'you use keep working. The date at the top of this page shows when it last changed.'),
    ]),
    ('Contact', 'Contact', [
        ('ul', [
            'Privacy: [privacy@getyield.io](mailto:privacy@getyield.io).',
            'Support: [support@getyield.io](mailto:support@getyield.io).',
            'Website: [getyield.io/privacy](/privacy).',
        ]),
    ]),
]

TERMS_SUMMARY = (
    'Yield helps you get more from the credit cards and recurring bills you already have. It tracks benefits, watches '
    'prices and bills, and helps you plan payments. You decide what to do, and you do it. **Yield is not a financial '
    'advisor, it never moves your money, and it does not promise any particular saving or credit outcome.** '
    'Demonstrations on our website and in our marketing use sample screens and illustrative figures.'
)

TERMS = [
    ('Acceptance', 'Agreeing to these Terms', [
        ('p', 'These Terms are an agreement between you and Yield LLC ("Yield", "we", "us"). You accept them in the app '
              'by tapping Agree and continue, or Continue with Apple, on a screen that shows them. By using this website, '
              'you agree to the parts of these Terms that apply to it. If you do not agree, do not use Yield.'),
    ]),
    ('What Yield is', 'What Yield is', [
        ('p', 'Yield is an informational tool for the credit cards and recurring bills you already have. Depending on what '
              'you turn on, it reads the card accounts you connect and the receipts you forward, and shows you benefits '
              'and credits, prices and refund windows, bills, card comparisons and payment timing.'),
        ('p', 'Features that use a third-party AI provider work only while you allow them through the AI permission in the '
              'app, as the [Privacy Policy](/privacy#s4) describes.'),
        ('p', 'Features vary by release and may be added, changed or removed. Nothing in these Terms commits us to keeping '
              'any particular feature available.'),
    ]),
    ('What Yield does not do', 'What Yield does not do', [
        ('p', 'These are deliberate limits.'),
        ('ul', [
            'Yield never moves money. Its access to your card accounts is read only, and it cannot make a payment, '
            'transfer funds or change a balance.',
            'Yield does not act for you. It does not file claims or disputes, place orders, cancel services, or contact a '
            'merchant or card issuer for you. You decide what to do, and you do it.',
            'Yield does not repair credit. It does not dispute information on your credit file, contact credit bureaus, '
            'or offer credit repair services.',
            'Yield does not open, close or apply for any account for you. When Yield shows other cards, they are '
            'suggested alternatives drawn from your own spending. They are informational only. They are not a '
            'recommendation to apply for any card, and they are not credit advice.',
            'Yield is not a financial institution, card issuer, insurer or merchant, and cannot approve, guarantee or '
            'compel any of them to do anything.',
        ]),
    ]),
    ('Payment plans', 'Payment plans', [
        ('p', 'Yield can help you plan payments to your card issuers. Yield never moves money and never makes a payment '
              'for you. The amounts and dates in a plan are estimates, and they can change. Yield does not decide what you '
              'can afford. You remain responsible for paying each card issuer at least the amount due, on time, whatever '
              'Yield shows.'),
    ]),
    ('Who can use Yield', 'Who can use Yield', [
        ('ul', [
            'You must be at least 18 years old and a legal resident of the United States.',
            'You must use your own accounts, and only accounts you are authorized to access.',
            'You must have at least one supported credit card to use the card features.',
            'There is one account per person. Do not share yours.',
            'You must give accurate information and keep your device and sign-in secure. You are responsible for '
            'everything done through your account.',
            'Tell us promptly at [support@getyield.io](mailto:support@getyield.io) if you think your account has been '
            'used without your permission.',
        ]),
        ('p', 'You can delete your account in the app: Settings, then Delete my account. Deletion is described in the '
              '[Privacy Policy](/privacy#s7).'),
    ]),
    ('Connected accounts', 'Connected accounts and your authorization', [
        ('ul', [
            'You authorize Yield, and the service providers acting for Yield, to access, retrieve, store and use '
            'information from the accounts you connect and the emails you forward, only to provide the service to you. '
            'You confirm you have the right to give us this information.',
            'Yield uses Plaid to connect your credit card accounts. When you connect one, you authorize Plaid to retrieve '
            "your account and transaction data and provide it to Yield. Plaid's own terms apply, at "
            '[plaid.com/legal](https://plaid.com/legal/).',
            'You can remove a card at any time in the app, or end this authorization by deleting your account. '
            'Information already retrieved is handled as the [Privacy Policy](/privacy#s7) describes.',
        ]),
        ('p', 'Card issuers sometimes change their systems, limit access or go offline. Data may therefore be delayed, '
              "incomplete or unavailable, and Yield is not responsible for a third party's outage."),
    ]),
    ('Receipt forwarding', 'Receipt forwarding', [
        ('p', 'Receipt forwarding is optional and is off until you turn it on. When you turn it on, you get a private '
              'forwarding address.'),
        ('ul', [
            'Yield receives only the emails you forward to that address. It does not connect to or read any mailbox.',
            'You are responsible for what you forward. Do not forward anything you do not want us to receive.',
            'Yield reads what you forward to find what you bought and what you paid.',
            'You can stop at any time. What we receive and how long we keep it is described in the '
            '[Privacy Policy](/privacy).',
        ]),
    ]),
    ('Supported cards', 'Supported cards', [
        ('ul', [
            'The cards Yield supports are listed in the app.',
            'We may add or remove supported cards at any time.',
            'Not every benefit on a supported card can be tracked automatically, and some ask you to confirm use yourself.',
        ]),
    ]),
    ('Pre-release versions', 'Pre-release versions', [
        ('p', "When we offer a pre-release version of Yield, for example through Apple's TestFlight, it may contain errors "
              'or lack features, and it may change or stop without notice. It is offered for testing, as is, and these '
              'Terms apply to it in full.'),
    ]),
    ('Marketing and demonstrations', 'Marketing, demonstrations and simulated screens', [
        ('p', 'Yield presents and explains its services using demonstrations. This section tells you exactly what those '
              'demonstrations are, so that nothing in our marketing is mistaken for a promise.'),
        ('h3', 'What we may show'),
        ('ul', [
            'Animated and interactive demonstrations of a workflow, shown inside a device frame or on a web page, that '
            'compress a process taking days or weeks into a few seconds.',
            'Simulated, recreated, illustrative or partially fictionalized product screens, including screens built from '
            'sample data, seeded demonstration accounts or design prototypes rather than a live account.',
            'Example merchants, products, card names, prices, dates, deadlines, credits, balances, percentages and dollar '
            'amounts, chosen to make a feature legible.',
            "Composite or representative scenarios, and narrated example days, which describe how the service is intended "
            "to behave rather than any individual's actual results.",
            'Screens from versions of the app that differ from the version currently available to you.',
        ]),
        ('h3', 'What that means'),
        ('ul', [
            'Demonstrations are illustrative, not guarantees. They show how Yield presents information and what it '
            'pursues on your behalf. They do not represent the results you or anyone else will obtain.',
            'Figures shown in marketing are examples. Any dollar amount, saving, credit, refund, points value, '
            'utilization figure, percentage or deadline shown in a demonstration is illustrative unless we expressly '
            'label it as a verified result.',
            'Screens may be simulated. Where a screen is a recreation or uses sample data, it is still intended to depict '
            'the product accurately, but it is not a recording of a real account.',
            'The product is what governs. If a demonstration and the app itself ever disagree, the behavior of the app as '
            'delivered to you governs, together with these Terms.',
            'Availability may differ. A feature shown in a demonstration may be limited, unavailable in your build, or '
            'dependent on which cards, merchants, issuers or bills you have.',
        ]),
        ('p', 'You grant us no rights over your data by viewing a demonstration, and we do not use your personal data to '
              'build them. Demonstrations are constructed from sample and seeded data. Where a real outcome is ever cited '
              'in marketing, it will be identified as such and used with permission.'),
        ('h3', 'Third party names'),
        ('p', 'Card names, issuer names, merchant names, product names and logos that appear in demonstrations or '
              'elsewhere in our marketing are the trademarks of their respective owners and are used to identify those '
              'products. Their appearance does not imply that the owner sponsors, endorses, is affiliated with, or has '
              'approved Yield.'),
    ]),
    ('Accuracy', 'Accuracy', [
        ('ul', [
            'Benefits, credits, earning rates and their rules change. Card issuers change them without notice, and what '
            'Yield shows may not be current.',
            'A price or a refund window Yield shows may be out of date, regional, promotional, or tied to a condition '
            "Yield cannot see. A window is our reading of a merchant's policy, not a commitment by the merchant, and the "
            'merchant decides.',
            'Matching a transaction to a merchant or a benefit is automated and can be wrong.',
            'Statement dates, reporting dates, balances and plan figures are estimates.',
        ]),
        ('p', 'Always check with the source. Before you act on anything Yield shows you, confirm it with your card issuer, '
              'your insurer, your provider or the merchant. You are responsible for the decisions you make and the '
              'actions you take.'),
    ]),
    ('Not financial advice', 'Not financial advice, and not credit repair', [
        ('p', 'Yield provides informational tools. It is not a financial advisor, credit counselor, credit repair '
              'organization, broker, insurance agent or tax advisor, and nothing it shows you is advice.'),
        ('ul', [
            'Yield does not recommend that you open, close, apply for or modify any credit account.',
            'Yield does not offer to improve, repair, rebuild or fix your credit record, history or rating, and does not '
            'offer advice or assistance for that purpose.',
            'Yield does not state or imply your likelihood of being approved for any credit product, credit line '
            'increase, refund, retention offer or claim.',
            'Yield does not dispute information with credit bureaus or furnishers on your behalf.',
            'Points and card comparisons are informational only.',
        ]),
        ('p', 'Credit information in Yield describes mechanics: what your accounts are likely to report, when they are '
              'likely to report it, and how a payment made before a statement closes changes the reported figure. Yield '
              'shows where your accounts stand and does not rate them. Any band or threshold shown reflects levels '
              'commonly cited in public scoring model documentation, and is not a score, a prediction of a score, or a '
              'promise about a score.'),
        ('p', 'Consult a licensed professional for advice about your particular situation.'),
    ]),
    ('No guaranteed outcomes', 'No guaranteed outcomes', [
        ('p', 'Yield describes what it pursues on your behalf. It does not warrant what you will receive.'),
        ('ul', [
            'We do not guarantee that any credit, refund, price adjustment, retention offer, rate reduction, credit line '
            'increase or saving will be granted, in any amount, or at all.',
            'We do not guarantee that a benefit will be recovered before it expires, that a price will fall, that a window '
            'will still be open, or that a merchant or issuer will honor a policy.',
            'We do not guarantee any change to your credit score, credit report, utilization or standing with any bureau, '
            'lender or issuer.',
            'We do not guarantee that Yield will detect every benefit, price change, bill increase, or missed earning '
            'opportunity, or that what it detects will be correct.',
            'We do not guarantee that the service will be uninterrupted, timely, secure or error free.',
        ]),
        ('p', 'Amounts described anywhere in the product as recovered or verified refer to credits Yield observed posting '
              'to a connected statement and matched to a charge. They are a record of what happened in your account, not '
              'a forecast, and not a promise of future results.'),
    ]),
    ('Acceptable use', 'Acceptable use', [
        ('p', 'You agree not to:'),
        ('ul', [
            'Use Yield for any unlawful purpose, or to try to obtain a refund, credit or adjustment you are not entitled to.',
            'Connect accounts you do not own or are not authorized to access.',
            'Reverse engineer, decompile, scrape, or try to extract the source or data of the service, except where that '
            'restriction is prohibited by law.',
            'Interfere with, overload, or try to gain unauthorized access to the service or its infrastructure.',
            'Use automated access, or resell, sublicense or commercially exploit the service or its output, without our '
            'written permission.',
        ]),
    ]),
    ('Intellectual property', 'Intellectual property', [
        ('ul', [
            'The Yield app, this website, their design, interfaces, animations, demonstrations, text and underlying '
            'software are owned by Yield and protected by intellectual property laws.',
            'You get a limited, personal, non transferable, revocable license to use the service for your own personal '
            'purposes.',
            'Credit card names, issuer names, merchant names, logos and benefit programs are trademarks of their '
            'respective owners.',
            'We are not affiliated with, endorsed by, or sponsored by any card issuer, merchant, insurer or provider.',
            'You keep ownership of your own data. You grant us the permission needed to operate the service for you, as '
            'described in the [Privacy Policy](/privacy).',
            'If you send us feedback, we may use it without obligation to you.',
        ]),
    ]),
    ('Limitation of liability', 'Limitation of liability', [
        ('p', 'To the maximum extent permitted by law:'),
        ('ul', [
            'Yield is provided as is and as available, without warranty of any kind, express or implied, including any '
            'implied warranty of merchantability, fitness for a particular purpose, accuracy or non infringement.',
            'We are not liable for missed benefits, expired credits, declined refunds or adjustments, missed or late '
            'payments, incorrect information, misclassified transactions, data delays, or any financial loss arising from '
            'your use of the service.',
            'We are not liable for the acts, omissions, policies or decisions of any card issuer, merchant, insurer, '
            'provider or other third party.',
            'We are not liable for indirect, incidental, special, consequential, exemplary or punitive damages, or for '
            'lost profits, revenue, data or goodwill.',
            'Our total aggregate liability is limited to the greater of the amount you paid us for the service in the '
            'twelve months before the claim, or one hundred United States dollars.',
            'You will defend and indemnify Yield against claims arising from your misuse of Yield or your breach of these '
            'Terms.',
        ]),
        ('p', 'Some jurisdictions do not allow certain exclusions or limitations, so parts of this section may not apply '
              'to you.'),
    ]),
    ('Termination', 'Termination', [
        ('ul', [
            'You may stop using Yield at any time by deleting your account in the app.',
            'We may suspend or terminate an account that violates these Terms, or where we reasonably believe it is '
            'necessary for legal or security reasons or to protect the service or another person.',
            'We may discontinue the service, or any part of it, with reasonable notice where practicable.',
            'Sections that by their nature should survive termination will survive, including payment plans, accuracy, '
            'not financial advice, no guaranteed outcomes, intellectual property, limitation of liability and governing '
            'law.',
        ]),
    ]),
    ('Notices and changes', 'Notices and changes', [
        ('p', 'We may give you notices and other communications electronically, in the app or by email to the address on '
              'your account, and these satisfy any requirement that they be in writing.'),
        ('p', 'We may update these Terms. If we change them materially, we will tell you in the app, show you what '
              'changed, and ask you to accept the new version. Until you accept it, the version you last accepted '
              'continues to apply to you, and the features you use keep working. The date at the top of this page shows '
              'when these Terms last changed.'),
    ]),
    ('Governing law', 'Governing law and disputes', [
        ('p', 'These Terms are governed by the laws of the State of Minnesota, without regard to its conflict of law rules. '
              'Disputes will be resolved through binding individual arbitration, and you and Yield each waive the right '
              'to take part in a class or representative action, except where that waiver is unenforceable. You may '
              'bring a qualifying claim in small claims court instead.'),
        ('p', 'You may opt out of arbitration within 30 days of first accepting these Terms by emailing '
              '[support@getyield.io](mailto:support@getyield.io). A change to this section applies only to claims arising '
              'after it, and comes with its own 30 day opt out.'),
    ]),
    ('Contact', 'Contact', [
        ('ul', [
            'Support: [support@getyield.io](mailto:support@getyield.io).',
            'Privacy: [privacy@getyield.io](mailto:privacy@getyield.io).',
            'Website: [getyield.io/terms](/terms).',
        ]),
    ]),
]
