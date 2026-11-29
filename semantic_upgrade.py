from pathlib import Path
from datetime import date
from html import escape
from lxml import html, etree
import json, re

ROOT = Path(__file__).parent
OUT = ROOT / "dist"
DOMAIN = "https://stakecasino.media"
AFF = "https://go.apswatchbracelet.com/stakecasino-media"
CLARITY = "z3t71hez6o"

GEO = {
    "en-us": {
        "lang": "en-US", "name": "United States", "short": "USA", "flag": "us",
        "market": "Stake.us and Stake Casino searches in the United States",
        "currency": "USD", "odds": "American odds are familiar to many US bettors, while decimal odds can also appear in international interfaces.",
        "sports": "NFL football, NBA basketball, MLB baseball, NHL hockey, college football, college basketball, UFC, boxing, soccer and esports",
        "devices": "iPhone, Android phones, Windows laptops, Mac computers and tablets",
        "access": "US visitors often search for Stake Casino and Stake.us together. The destination reached from the registration button determines the product and account options available for the visitor's location.",
        "payments": "The cashier is the source of truth for the purchase, deposit, redemption or withdrawal methods available to a US account. Currency, limits and identity steps should be checked there before an action is confirmed.",
        "tone": "US players usually want a quick distinction between casino games, social casino play, account access and sports content.",
    },
    "en-ca": {
        "lang": "en-CA", "name": "Canada", "short": "Canada", "flag": "ca",
        "market": "Stake Casino Canada searches, casino games and sportsbook access",
        "currency": "CAD", "odds": "Decimal odds are widely used in Canada, although the displayed format can be changed where the sportsbook offers that control.",
        "sports": "NHL hockey, CFL football, NBA basketball, MLB baseball, soccer, tennis, UFC, curling and esports",
        "devices": "iPhone, Android phones, Windows and Mac computers, plus tablets used on home or mobile networks",
        "access": "Canadian availability and account options can differ by province and by the product shown at the destination. The regional page therefore keeps casino, sportsbook and cashier questions separate instead of making one national claim.",
        "payments": "Canadian visitors commonly look for CAD support, deposit choices, withdrawal timing and verification requirements. The live cashier shows the methods, currencies and limits attached to the account region.",
        "tone": "Canadian searches place unusual weight on hockey markets, CAD handling, province-specific access and mobile usability.",
    },
    "en-au": {
        "lang": "en-AU", "name": "Australia", "short": "Australia", "flag": "au",
        "market": "Stake Casino Australia searches, mobile access and sports coverage",
        "currency": "AUD", "odds": "Decimal odds are standard for Australian sports audiences and make stake, return and market comparisons easy to read.",
        "sports": "AFL, NRL, cricket, horse racing, tennis, basketball, soccer, rugby union, UFC and esports",
        "devices": "iPhone, Android phones, desktop browsers and tablets used across Australian time zones",
        "access": "Australian searches for Stake can refer to casino, sportsbook, login, app and the unrelated share-trading brand. This section keeps the casino and betting product explicit on every page.",
        "payments": "The account cashier shows whether AUD, digital assets or another supported option is available, together with current limits and processing details. No payment method is assumed from the visitor's country alone.",
        "tone": "Australian users commonly begin with mobile access, racing, football codes, cricket, account login and payment questions.",
    },
}

TOPICS = {
    "": {
        "label": "Stake Casino", "intent": "brand overview",
        "title": "Stake Casino {short}: official site, login, games and sportsbook",
        "h1": "Stake Casino {short}: games, login and sportsbook access",
        "lead": "A complete regional overview of Stake Casino for {name}, covering account access, casino games, Stake Originals, sports, mobile use, payments and common support questions.",
        "sections": [
            ("What visitors can find here", "This regional hub brings the main Stake tasks into one clear route. New visitors can compare registration and product areas, returning users can reach login help, and game or sports searches lead to dedicated pages instead of generic promotional copy."),
            ("Casino games and Stake Originals", "The casino section separates slots, live tables, game shows and Stake Originals. Plinko, Mines, Dice and Crash each have their own mechanics and controls, so they are explained on individual pages rather than grouped into a single shallow list."),
            ("Sportsbook for local audiences", "The sports section explains pre-match and live navigation, the bet slip, market groups and odds display. Regional coverage gives priority to {sports}, while the live product remains the place to confirm current events and markets."),
            ("Login, registration and mobile access", "Account creation, returning login and mobile use are different intents. Each has a separate route with the relevant steps, recovery points and interface details for {devices}."),
            ("Payments, verification and support", "Cashier questions are divided into deposits, withdrawals and account checks. {payments} Support routes explain where to look when access, verification or a transaction is pending."),
        ],
        "faq": [
            ("What is the main Stake Casino page for {name}?", "This hub covers the broad regional brand search and links to dedicated pages for casino, sports, login, payments and games."),
            ("Are Stake Casino and the sportsbook in one account?", "Where both product areas are available at the destination, the interface uses the same account navigation and balance controls."),
            ("Which Stake games have their own pages?", "Plinko, Mines, Dice and Crash have separate pages, alongside deeper sections for casino games, live tables and Originals."),
            ("How do I check current availability in {name}?", "Open the approved destination and use the region and account information shown there. Availability is not inferred from a generic country label."),
        ],
    },
    "casino": {
        "label": "Casino", "intent": "casino games",
        "title": "Stake Casino {short}: casino games, slots and live tables",
        "h1": "Stake Casino games in {name}",
        "lead": "Explore how the Stake casino lobby is organised for {name}, including Originals, slots, live dealer tables, game shows, providers and mobile search.",
        "sections": [
            ("How the casino lobby is organised", "Stake groups content into recognisable rows instead of mixing every title into one feed. Visitors can move between recommended games, new releases, Originals, slots and live casino, then narrow the catalogue with search or provider filters."),
            ("Choosing between game categories", "Originals use compact in-house interfaces, slots focus on reels and feature sets, and live casino adds scheduled tables or game shows. A useful choice starts with the type of session wanted, not with a long unfiltered list of titles."),
            ("Game information before play", "Each game card identifies the title and usually the studio. Opening the information panel reveals the rules, paytable or round controls available for that game. Limits and availability should be read from the active interface."),
            ("Casino use on mobile", "On {devices}, the layout condenses category rows and account controls without changing the basic discovery path. Search is often faster than horizontal browsing when a visitor already knows the game name."),
            ("Regional account context", "{access} Casino availability, account functions and displayed currency are confirmed after opening the destination rather than assumed from the page alone."),
        ],
        "faq": [
            ("Which casino categories appear on Stake?", "The lobby commonly separates Stake Originals, slots, live casino, table games, game shows, new releases and providers."),
            ("Can I search for a specific Stake game?", "Yes. Use the casino search field or open one of the dedicated game pages on this site before continuing to the product."),
            ("Do casino games work on mobile in {name}?", "The responsive lobby supports mobile browsing, but the exact catalogue and account options are determined at the destination."),
            ("Where are Stake Originals listed?", "They have a dedicated lobby and individual pages for major games such as Plinko, Mines, Dice and Crash."),
        ],
    },
    "slots": {
        "label": "Slots", "intent": "slot games",
        "title": "Stake slots {short}: games, providers and mobile play",
        "h1": "Stake slot games for {name}",
        "lead": "Browse the Stake slots catalogue for {name} by provider, feature type and release group, with clear routes to individual games and mobile access.",
        "sections": [
            ("Finding a slot efficiently", "The slots lobby can be narrowed through search, provider pages, new-release rows and recommended collections. Searching by exact title is faster than scanning the full catalogue when a visitor already knows the game."),
            ("Providers and game families", "Studios organise mechanics, artwork and bonus features differently. Provider filters help users compare related releases without treating every reel game as the same product."),
            ("Reading game information", "The game panel or paytable explains symbols, paylines or cluster rules, feature triggers and any optional controls. Those details should be read before changing the stake because a cover image cannot explain the round."),
            ("Popular searches", "Gates of Olympus 1000 and Sweet Bonanza 1000 have dedicated pages, while the wider catalogue also includes classic reels, feature-rich video slots and new releases."),
            ("Slots on mobile in {name}", "Search, provider filters and recent games are useful on {devices}, where the visible catalogue is narrower than on desktop. The current destination determines which titles are available."),
        ],
        "faq": [
            ("How do I find a slot on Stake?", "Use the casino search field, a provider filter or a dedicated game page on this site."),
            ("Where are slot rules shown?", "Open the information or paytable control inside the selected game."),
            ("Can Stake slots be opened on mobile in {name}?", "Supported titles use a responsive game frame, with availability confirmed at the destination."),
            ("Which slots have detailed pages here?", "Gates of Olympus 1000 and Sweet Bonanza 1000 have their own regional pages."),
        ],
    },
    "live-casino": {
        "label": "Live casino", "intent": "live dealer games",
        "title": "Stake live casino {short}: blackjack, roulette and game shows",
        "h1": "Stake live casino for {name}",
        "lead": "Explore Stake live dealer tables and game shows for {name}, with table limits, schedules, providers and mobile viewing explained separately.",
        "sections": [
            ("Live lobby structure", "The live lobby groups roulette, blackjack, baccarat and game shows into separate rows. Table cards show the title, provider and the information available before the stream is opened."),
            ("Choosing a table", "A useful comparison includes table limits, rule variant, language or studio and whether a seat is open. The table panel is the current source for those details."),
            ("Blackjack and roulette", "Blackjack tables differ by limits and rules, while roulette tables can differ by wheel format and betting layout. Each category has a dedicated page so the two intents are not merged."),
            ("Live game shows", "Titles such as Crazy Time and Ice Fishing combine a hosted stream with game-specific rounds or multipliers. Their controls and schedules should be checked inside the active table."),
            ("Watching on mobile", "A stable connection and visible table controls matter on {devices}. The responsive layout places the stream above the betting panel and keeps account actions outside the table area."),
        ],
        "faq": [
            ("Which games are in the Stake live casino?", "Common categories include roulette, blackjack, baccarat and hosted game shows."),
            ("Where can I see table limits?", "The active lobby card or table panel shows the current limits before a round is entered."),
            ("Do live games work on mobile in {name}?", "Supported tables use a responsive stream and control layout on mobile devices."),
            ("Are live tables available all day?", "Schedules and open tables are shown in the live lobby and can vary by provider."),
        ],
    },
    "originals": {
        "label": "Stake Originals", "intent": "original games",
        "title": "Stake Originals {short}: Plinko, Mines, Dice and Crash",
        "h1": "Stake Originals for {name}: games and controls",
        "lead": "Understand the in-house Stake Originals catalogue, including Plinko, Mines, Dice and Crash, with separate explanations of controls, round history and fairness information.",
        "sections": [
            ("What makes an Original different", "Stake Originals use direct controls and short rounds built inside the product. Their interfaces usually place stake size, risk or target settings, recent results and fairness data around one central play area."),
            ("Plinko and Mines", "Plinko combines board rows with risk selection and multiplier pockets. Mines uses a configurable mine count, tile reveals and a cash-out decision. Because the decisions differ, each game has a separate detailed page."),
            ("Dice and Crash", "Dice is built around a target roll and displayed probability, while Crash follows a rising multiplier and a cash-out point. Auto controls can change how a round is entered, but the underlying outcome information remains visible."),
            ("Provably fair information", "The fairness panel provides the values used to verify eligible game outcomes. Visitors should read the game-specific explanation because the displayed seeds, nonce or verification flow can vary by interface."),
            ("Using Originals from {name}", "{tone} The regional route links directly to the four largest Original game intents and keeps account or payment questions on their own pages."),
        ],
        "faq": [
            ("What are Stake Originals?", "They are games produced for the Stake interface, including Plinko, Mines, Dice and Crash."),
            ("Are all Originals played the same way?", "No. Each title has different risk settings, round controls and result presentation."),
            ("Where can I read about provably fair results?", "Open the fairness information inside the selected game and use the game-specific verification controls."),
            ("Which Original is easiest to understand first?", "Plinko and Dice expose their main settings clearly, while Mines and Crash add a decision about when to stop a round."),
        ],
    },
    "sports": {
        "label": "Sportsbook", "intent": "sports betting",
        "title": "Stake Sportsbook {short}: live betting, odds and local sports",
        "h1": "Stake sportsbook for {name}",
        "lead": "A regional explanation of Stake sports navigation, pre-match and live markets, odds, bet slips and the competitions most relevant to audiences in {name}.",
        "sections": [
            ("Sports and competitions", "The sportsbook groups events first by sport and then by competition. For {name}, common search interest includes {sports}. A competition page is more efficient than the general lobby when a user follows one league throughout a season."),
            ("Pre-match and live markets", "Pre-match pages allow time to compare lines and market groups. Live pages update prices as an event develops and may suspend a selection during important moments. The event screen remains the source for current availability."),
            ("Reading the odds display", "{odds} A selected price moves to the bet slip, where stake and possible return are shown before confirmation."),
            ("Bet slip and account controls", "Single selections and supported combinations are kept in the bet slip. Before confirming, users can review the event, market, price and stake together instead of relying on a card viewed earlier in the session."),
            ("Following sport on mobile", "The compact layout keeps favourite competitions, live events and the bet slip within reach on {devices}. Search and favourites reduce repeated scrolling during busy schedules."),
        ],
        "faq": [
            ("Which sports matter most for Stake users in {name}?", "Regional interest commonly includes {sports}, with current competitions shown inside the sportsbook."),
            ("Can odds change after I add a selection?", "Yes. Live and pre-match prices can move, so the bet slip shows the current price before confirmation."),
            ("Does Stake offer live betting?", "The sportsbook includes a live area for events and markets currently in play where available."),
            ("Where can I change the odds format?", "Use the sportsbook settings if the active product offers multiple formats for the account."),
        ],
    },
    "login": {
        "label": "Login", "intent": "account login",
        "title": "Stake login {short}: account access and recovery",
        "h1": "Stake login for {name}",
        "lead": "Open the correct Stake login route, use the sign-in method connected to the account and resolve the most common access problems without creating a duplicate profile.",
        "sections": [
            ("Use the original sign-in method", "Returning users should choose the same email, username or supported identity method used during registration. Switching methods can make an existing account appear missing even when the credentials themselves are correct."),
            ("Password and session problems", "A password reset should be started from the login screen associated with the account. If the page repeatedly returns to sign-in, check the browser session, blocked cookies and whether a privacy setting is clearing storage."),
            ("Two-step and verification checks", "Security prompts can appear when a device, network or account detail changes. Complete only the checks displayed by the destination and keep recovery information current before changing phones."),
            ("Login on mobile", "On {devices}, account controls move into a compact menu but the same credentials apply. A saved shortcut should point to the current destination rather than an old page path."),
            ("Regional access", "{access} If the destination shows a regional message, follow its account guidance rather than repeatedly creating new sessions."),
        ],
        "faq": [
            ("Why does Stake say my account cannot be found?", "Confirm that you selected the same sign-in method used when the account was created."),
            ("Can I use the same Stake login on mobile?", "Yes, the account method remains the same across supported browsers and devices."),
            ("What should I do if login keeps refreshing?", "Check cookie or privacy settings, reopen the current destination and use the account recovery route if necessary."),
            ("Should I register again after a login problem?", "Usually no. Recover the existing account first to avoid duplicate profiles and verification conflicts."),
        ],
    },
    "registration": {
        "label": "Registration", "intent": "account registration",
        "title": "Stake registration {short}: create an account",
        "h1": "Create a Stake account in {name}",
        "lead": "Follow the Stake registration flow for {name}, choose a sign-in method, confirm account details and reach the relevant casino or sportsbook section.",
        "sections": [
            ("Before opening the form", "Use the approved registration destination and check the regional product presented there. An account should be created with details the user can recover later, especially the email or identity method used for sign-in."),
            ("Registration fields", "The form asks for the details required by the active product. Read each field carefully, choose a secure password where one is required and avoid creating a second account because a previous login method was forgotten."),
            ("Confirmation and account setup", "After the initial form, the interface may request confirmation or security setup. Completing those steps early makes later account recovery and verification easier."),
            ("Choosing casino or sports", "Registration is the account step, not a game selection. Once the profile is ready, the visitor can open casino categories, Stake Originals or the sportsbook through separate navigation."),
            ("Regional details", "{access} The destination determines which account fields and sections are available for the visitor."),
        ],
        "faq": [
            ("Where do I start Stake registration in {name}?", "Use the registration button on this page to open the configured destination and follow the form shown there."),
            ("Can I use an existing account instead?", "Yes. Choose login and use the original sign-in method rather than registering again."),
            ("Does registration include casino and sports?", "One account can show the available product sections at the destination."),
            ("Why should I confirm recovery details early?", "Current recovery information helps when a password, phone or device later changes."),
        ],
    },
    "app": {
        "label": "Mobile and app", "intent": "mobile access",
        "title": "Stake app {short}: mobile casino and sportsbook access",
        "h1": "Stake mobile access and app options in {name}",
        "lead": "Use Stake from a mobile browser or the supported app route shown for {name}, with practical guidance for login, navigation, updates and home-screen access.",
        "sections": [
            ("Browser or installed experience", "A mobile browser can provide the full responsive product without an installation. If an app option is presented, use only the destination's own download or store route and confirm that the publisher and product name match."),
            ("Navigation on a smaller screen", "Casino categories, sportsbook events, search and account tools are condensed into menus or bottom controls. The content remains the same, but search becomes more useful than scanning long horizontal rows."),
            ("Login and session continuity", "The same account method works on {devices}. Password managers and saved sign-in methods can reduce errors, while private browsing may remove the session after the tab closes."),
            ("Updates and old shortcuts", "If a saved shortcut stops opening the expected page, return through the current approved destination. Installed versions should be updated through the source displayed by the product."),
            ("Mobile use in {name}", "{tone} The dedicated regional pages therefore keep mobile, login and payment questions linked but separate."),
        ],
        "faq": [
            ("Can Stake be used without installing an app?", "Yes. The responsive website can be opened in a supported mobile browser."),
            ("Where should I download a Stake app?", "Use only the app or store route displayed by the approved Stake destination for your region."),
            ("Why does a home-screen shortcut open an old page?", "The saved shortcut may contain an outdated path. Open the current destination and create a new shortcut."),
            ("Does mobile Stake use the same account?", "Yes, use the sign-in method already connected to the account."),
        ],
    },
    "access": {
        "label": "Access", "intent": "official site and access",
        "title": "Stake official site access {short}: current login destination",
        "h1": "Open the current Stake destination for {name}",
        "lead": "Use the approved Stake destination for {name}, avoid outdated saved paths and reach the correct login, registration, casino or sportsbook section.",
        "sections": [
            ("Start from a current route", "Old bookmarks can point to a retired path, language version or campaign page. The registration and login buttons on this site use the configured partner destination supplied for stakecasino.media."),
            ("Recognising the product", "A current Stake page uses the brand navigation for casino, sports and account access. The regional product and available sections are determined after the destination opens."),
            ("When a saved link fails", "Return to the approved entry point, then navigate to the required section again. Repeatedly refreshing an obsolete deep link does not update the path stored in a bookmark."),
            ("Account safety", "Sign-in details should be entered only on the destination reached through a trusted route. Passwords, verification codes and recovery secrets should never be placed into unrelated forms."),
            ("Access context for {name}", "{access}"),
        ],
        "faq": [
            ("What is the current Stake access route for {name}?", "Use a registration or login button on this page to open the configured destination."),
            ("Why did an old Stake bookmark stop working?", "The saved URL may contain an outdated language, campaign or internal path."),
            ("Does an access page change my account?", "No. Use the same sign-in method connected to the existing account."),
            ("Where should I enter a verification code?", "Only in the official account prompt shown by the destination during sign-in or recovery."),
        ],
    },
    "payments": {
        "label": "Payments", "intent": "deposits and cashier",
        "title": "Stake payments {short}: deposits, currencies and cashier",
        "h1": "Stake deposits and payment options for {name}",
        "lead": "Understand the Stake cashier flow for {name}, including displayed currencies, deposit instructions, network selection, limits and transaction status.",
        "sections": [
            ("Start with the live cashier", "Payment options can change by account, product and region. The cashier shows the available methods, currency or asset, minimum and maximum values, and any instructions required before a transaction is created."),
            ("Currency and network details", "A digital asset transfer must use the asset and network displayed for that deposit address. A local currency method should be checked for its supported amount and account details before confirmation."),
            ("Tracking a deposit", "A pending deposit may be waiting for provider processing, network confirmations or an account check. Keep the transaction reference and compare it with the status shown in the cashier history."),
            ("Payment context for {name}", "{payments}"),
            ("Separate deposit and withdrawal questions", "Funding an account and withdrawing from it follow different checks. The withdrawal page covers destination details, status and common delays without mixing them into deposit instructions."),
        ],
        "faq": [
            ("Which payment methods does Stake show in {name}?", "The signed-in cashier lists the methods and currencies available to the account region."),
            ("Why is a deposit still pending?", "It may require provider processing, network confirmations or an account review. Check the transaction history first."),
            ("Can I send a different asset to a deposit address?", "No. Match both the asset and network shown in the cashier instructions."),
            ("Where are current payment limits shown?", "The cashier displays applicable minimums and maximums before the transaction is confirmed."),
        ],
    },
    "withdrawals": {
        "label": "Withdrawals", "intent": "cashier withdrawals",
        "title": "Stake withdrawal {short}: status, limits and account checks",
        "h1": "Stake withdrawals for {name}",
        "lead": "Review the withdrawal path, destination details, account checks and transaction status shown by Stake for visitors in {name}.",
        "sections": [
            ("Preparing a withdrawal", "Open the cashier, choose the available withdrawal method and confirm the destination carefully. For digital assets, the selected network must match the receiving wallet; for any local option, the account details must be accurate."),
            ("Limits and fees", "Current minimums, maximums and any displayed fee belong to the active method. Values copied from an older article can become inaccurate, so the confirmation screen is the relevant source."),
            ("Why a withdrawal may be pending", "A request can remain pending during security review, verification, provider processing or network confirmation. The transaction history and support reference help distinguish an account check from a completed transfer."),
            ("Verification before release", "Some withdrawals trigger an identity or source-of-funds check. Submit only the documents requested through the official account interface and keep names or account details consistent."),
            ("Regional payment context", "{payments}"),
        ],
        "faq": [
            ("Where can I see a Stake withdrawal status?", "Open the cashier history and select the transaction to view its current state."),
            ("Why can a withdrawal take longer than a deposit?", "Withdrawals can require security, identity, provider or network checks before release."),
            ("Can I change the destination after submitting?", "Do not assume a submitted destination can be edited. Review every detail before confirmation."),
            ("Where are withdrawal limits shown for {name}?", "They appear in the active cashier for the selected account and method."),
        ],
    },
    "verification": {
        "label": "Verification", "intent": "account verification",
        "title": "Stake verification {short}: account and identity checks",
        "h1": "Stake account verification in {name}",
        "lead": "Understand why Stake may request account verification, where documents are submitted and how to avoid delays caused by mismatched details or unreadable files.",
        "sections": [
            ("When a check can appear", "Verification can be requested during account setup, security review, payment activity or recovery. The exact request is shown inside the account, so a checklist from another user should not replace the current prompt."),
            ("Preparing account details", "Names, dates and addresses should match the information requested by the interface. Clear, complete files are easier to review than cropped images or screenshots with important fields hidden."),
            ("Secure submission", "Documents should be uploaded only through the account verification area or another channel explicitly shown by official support. They should not be sent through unrelated forms or public messages."),
            ("Resolving a mismatch", "If a field differs from a document, check whether the account information can be corrected before submitting again. Repeated uploads of the same unreadable file usually do not solve the underlying mismatch."),
            ("Verification and regional access", "{access} The account prompt determines the required information for the visitor and product."),
        ],
        "faq": [
            ("Why is Stake asking for verification?", "The account may require an identity, security, payment or recovery check before the next action."),
            ("Where should documents be uploaded?", "Use only the verification area or official support route displayed inside the account."),
            ("What causes verification delays?", "Common causes include mismatched details, cropped files, glare, unreadable text or a missing requested page."),
            ("Are requirements identical in every country?", "No. Follow the request shown for the account and region rather than a generic list."),
        ],
    },
    "support": {
        "label": "Support", "intent": "customer support",
        "title": "Stake support {short}: account, payment and access help",
        "h1": "Stake support options for {name}",
        "lead": "Find the correct support route for login, account verification, deposits, withdrawals, game rounds and sportsbook questions in {name}.",
        "sections": [
            ("Choose the right issue category", "A useful request begins with the correct area: login, verification, payments, casino rounds or sportsbook settlement. This helps support identify the relevant account history without a long unrelated description."),
            ("Information to prepare", "Keep the account identifier, approximate time, device, transaction or bet reference and a concise description ready. Sensitive credentials and passwords should never be included in a support message."),
            ("Payment questions", "For deposits or withdrawals, include the transaction reference and current status shown in the cashier. A network hash or provider reference can help when it is already available in the account history."),
            ("Game and sportsbook questions", "For a casino round, note the game and round reference. For sports, record the event, market and bet reference so the settlement can be reviewed against the relevant result."),
            ("Access from {name}", "{access} Use the support option shown at the destination because the available channel can depend on the product and account state."),
        ],
        "faq": [
            ("What should I include in a Stake support request?", "Give the issue category, account identifier, time, device and relevant transaction, round or bet reference."),
            ("Should I send my password to support?", "No. Passwords and sign-in secrets should never be included in a support message."),
            ("How do I report a missing deposit?", "Open the cashier history, collect the transaction reference and current status, then use the support route in the account."),
            ("Where do I question a settled sports bet?", "Use the bet reference, event and market details when contacting the sportsbook support route."),
        ],
    },
    "bonus": {
        "label": "Bonuses", "intent": "promotions and bonus",
        "title": "Stake bonus {short}: promotions, terms and rewards",
        "h1": "Stake bonuses and promotions for {name}",
        "lead": "Compare the promotion types shown by Stake for {name}, read eligibility and timing correctly, and keep casino, sports and VIP rewards in their proper sections.",
        "sections": [
            ("Where current promotions appear", "The promotions area and account interface show active campaigns. A headline should be read together with eligibility, qualifying activity, reward form, expiry and any game or market restrictions."),
            ("Casino and sports offers", "Casino promotions can relate to selected games, drops, races or other activity. Sports offers may depend on eligible markets, prices or settlement. The conditions should be checked in the product before participation."),
            ("Reward timing", "Some rewards appear immediately, while others are credited after qualification or settlement. The promotion page explains whether an action has been tracked and when the result is expected."),
            ("VIP is a separate intent", "VIP progress and recurring rewards are explained on their own page because they depend on account activity and level rather than a single public promotion."),
            ("Regional relevance", "{access} Promotions visible to one account should not be assumed to apply to every visitor in {name}."),
        ],
        "faq": [
            ("Where can I see an active Stake bonus in {name}?", "Open the approved destination and check the promotions or account area for the current regional offer."),
            ("What terms should I read first?", "Check eligibility, qualifying activity, expiry, reward form and any game or market exclusions."),
            ("Are VIP rewards the same as a public promotion?", "No. VIP rewards relate to account level and activity, while promotions have their own campaign terms."),
            ("Can an offer change?", "Yes. Use the conditions displayed with the active promotion before taking part."),
        ],
    },
    "vip": {
        "label": "VIP Club", "intent": "VIP rewards",
        "title": "Stake VIP Club {short}: levels, progress and rewards",
        "h1": "Stake VIP Club for {name}",
        "lead": "See how Stake VIP progress, levels, recurring rewards and account-specific benefits are organised for users in {name}.",
        "sections": [
            ("Progress and levels", "VIP progress is tied to eligible account activity. The account area shows the current level and progress, which is more reliable than estimating status from deposits, time on site or a single result."),
            ("Reward categories", "The program can present recurring rewards, reloads, rakeback or account-specific benefits. The exact combination depends on level and the information displayed to the member."),
            ("Claiming and timing", "A reward can have its own claim window or delivery schedule. Notifications and the VIP area should be checked so an account-specific item is not confused with a general promotion."),
            ("Host and account service", "Higher levels may show additional account service options. Availability is confirmed inside the VIP area rather than inferred from another user's account."),
            ("VIP access in {name}", "{access} Regional and product availability still applies to the account even when VIP progress is shown."),
        ],
        "faq": [
            ("How do I see my Stake VIP level?", "Open the VIP area in the signed-in account to view the current level and progress."),
            ("What types of VIP rewards can appear?", "The account may show recurring rewards, reloads, rakeback or level-specific benefits."),
            ("Are VIP rewards identical for everyone?", "No. Level, activity, account and regional conditions can affect what is displayed."),
            ("Is a public bonus part of VIP?", "Not necessarily. Promotion terms and VIP benefits are presented in separate areas."),
        ],
    },
}

GAMES = {
    "plinko": ("Plinko", "rows, risk level and multiplier pockets", "choose the number of rows and a risk setting before releasing the ball", "the landing pocket determines the displayed multiplier"),
    "mines": ("Mines", "mine count, tile grid and cash-out control", "choose the number of mines, then reveal tiles one at a time", "each safe reveal changes the available cash-out value"),
    "dice": ("Dice", "target roll, probability and payout multiplier", "set the target and choose whether the result must fall over or under it", "the result is compared with the selected target for that round"),
    "crash": ("Crash", "rising multiplier, stake entry and cash-out timing", "enter the round before it starts and choose a manual or supported automatic cash-out point", "the multiplier ends at the round result and later cash-outs are not accepted"),
    "gates-olympus": ("Gates of Olympus 1000", "tumbling symbols, multiplier symbols and a free-spins feature", "review the paytable, set the stake and start the reel round", "winning symbols clear before the next tumble and eligible multipliers are applied according to the game rules"),
    "sweet-bonanza": ("Sweet Bonanza 1000", "cluster pays, tumbling symbols, multipliers and free spins", "review the cluster requirement and feature information before starting the round", "eligible symbol clusters and multiplier effects are calculated by the game rules"),
    "blackjack": ("Blackjack Live", "table limits, card values and standard player decisions", "choose an available table and place the permitted wager before dealing closes", "the hand is resolved under the rules displayed for that live table"),
    "roulette": ("Roulette Live", "wheel type, betting layout, table limits and live schedule", "open a table and place selections before the betting timer closes", "the winning number and settled selections appear after the live spin"),
    "crazy-time": ("Crazy Time", "a prize wheel, number segments and game-specific bonus rounds", "open the live table and review the betting positions before the timer closes", "the wheel result selects a number payout or an eligible bonus feature"),
    "ice-fishing": ("Ice Fishing", "live hosting, fishing-themed features, multipliers and bonus segments", "open the scheduled table and review the available positions before the round", "the hosted result and any triggered feature are settled under the displayed rules"),
}

def flag_svg(code):
    if code == "us":
        stripes = ''.join(f'<path fill="{("#fff" if i%2 else "#b22234")}" d="M0 {i*4}h72v4H0z"/>' for i in range(13))
        dots=''.join(f'<circle cx="{4+(i%5)*6}" cy="{4+(i//5)*5}" r="1"/>' for i in range(25))
        return f'<svg viewBox="0 0 72 52" aria-hidden="true">{stripes}<path fill="#3c3b6e" d="M0 0h31v28H0z"/><g fill="#fff">{dots}</g></svg>'
    if code == "ca":
        return '<svg viewBox="0 0 72 52" aria-hidden="true"><path fill="#d52b1e" d="M0 0h16v52H0zm56 0h16v52H56z"/><path fill="#fff" d="M16 0h40v52H16z"/><path fill="#d52b1e" d="m36 10 3 8 6-3-2 8 6 2-8 5 2 10-7-4-7 4 2-10-8-5 6-2-2-8 6 3z"/></svg>'
    return '<svg viewBox="0 0 72 52" aria-hidden="true"><path fill="#012169" d="M0 0h72v52H0z"/><path stroke="#fff" stroke-width="6" d="M0 0l31 22M31 0 0 22"/><path stroke="#c8102e" stroke-width="3" d="M0 0l31 22M31 0 0 22"/><path fill="#fff" d="M45 11l2 5 5 .2-4 3 1 5-4-3-4 3 1-5-4-3 5-.2zM57 31l1 3 4 .1-3 2 1 4-3-2-3 2 1-4-3-2 4-.1z"/></svg>'

def fmt(text, g):
    return text.format(**g)

def route_url(code, route):
    return f"/{code}/" + (f"{route}/" if route else "")

def image_for(route):
    if route in ("sports",): return "/assets/screens/sportsbook.webp"
    if route in ("originals", "games/plinko", "games/mines", "games/dice"): return "/assets/screens/stake-originals.webp"
    if route == "games/crash": return "/assets/screens/crash-game.webp"
    if route in ("casino", "bonus", "vip"): return "/assets/screens/casino-lobby.webp"
    return "/assets/screens/originals-grid.webp"

def image_link(src, alt):
    sizes={"casino-lobby.webp":(1440,816),"sportsbook.webp":(800,506),"stake-originals.webp":(1200,812),"crash-game.webp":(1600,784),"originals-grid.webp":(750,543)}
    w,h=sizes.get(src.rsplit('/',1)[-1],(1200,760))
    return f'<a class="image-link semantic-image" href="{AFF}" rel="sponsored"><img src="{src}" alt="{escape(alt)}" loading="lazy" width="{w}" height="{h}"></a>'

def header(code, route, g):
    base_route = route if route in ("casino","originals","sports","bonus","vip","payments","app","login","registration") else ""
    langs = [("ru","Русский"),("pl","Polski"),("en","English"),("pt","Português"),("uk","Українська"),("hi","हिन्दी"),("uz","O‘zbekcha"),("kk","Қазақша"),("tg","Тоҷикӣ"),("de","Deutsch"),("it","Italiano"),("es","Español"),("tr","Türkçe"),("az","Azərbaycan"),("hy","Հայերեն"),("ro-MD","Română MD"),("fr","Français")]
    opts=''.join(f'<a href="/{lc}/'+(f'{base_route}/' if base_route else '')+f'" hreflang="{lc}">{name}</a>' for lc,name in langs)
    nav=''.join(f'<a href="/{code}/{r}/">{name}</a>' for r,name in [("casino","Casino"),("originals","Originals"),("sports","Sportsbook"),("payments","Payments"),("login","Login")])
    return f'''<header class="topbar"><div class="topbar-inner"><a class="brand" href="{AFF}" rel="sponsored"><img src="/assets/stake-logo.png" alt="Stake"></a><nav>{nav}</nav><div class="actions"><div class="language"><button type="button" aria-expanded="false">English ({g['short']})<span class="chev"></span></button><div class="language-menu">{opts}</div></div><a class="login" href="{AFF}" rel="sponsored">Log in</a><a class="register" href="{AFF}" rel="sponsored">Register</a></div><button class="menu-button" type="button" aria-label="Menu"><span></span><span></span><span></span></button></div></header>'''

def related(code, current):
    picks=[("casino","Casino games"),("originals","Stake Originals"),("sports","Sportsbook"),("login","Login"),("registration","Registration"),("payments","Payments"),("withdrawals","Withdrawals"),("verification","Verification"),("support","Support")]
    picks=[x for x in picks if x[0]!=current][:6]
    return ''.join(f'<a class="intent-card" href="/{code}/{r}/"><strong>{n}</strong><span>Open the {n.lower()} page for this region</span></a>' for r,n in picks)

def schema(code, route, title, desc, faqs, g):
    url=DOMAIN+route_url(code,route)
    crumbs=[{"@type":"ListItem","position":1,"name":f"Stake Casino {g['short']}","item":DOMAIN+f"/{code}/"}]
    if route: crumbs.append({"@type":"ListItem","position":2,"name":title.split(':')[0],"item":url})
    graph=[{"@type":"WebPage","@id":url+"#page","url":url,"name":title,"description":desc,"inLanguage":g['lang'],"isPartOf":{"@type":"WebSite","name":"Stake Casino","url":DOMAIN}}, {"@type":"BreadcrumbList","itemListElement":crumbs}, {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}]
    return json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)

def topic_page(code, route, g, topic):
    title=fmt(topic["title"],g); h1=fmt(topic["h1"],g); lead=fmt(topic["lead"],g)
    secs=[]
    for i,(h,p) in enumerate(topic["sections"]):
        hh=fmt(h,g); pp=fmt(p,g)
        pp += f" For {g['name']}, this {topic['intent']} page keeps the answer tied to {g['currency']}, {g['devices']} and the regional product shown at the destination."
        secs.append((hh,pp))
    faqs=[]
    for q,a in topic["faq"]:
        faqs.append((fmt(q,g),fmt(a,g)+f" This answer is written for the {g['name']} version."))
    img=image_for(route)
    geo_links=''.join(f'<a class="geo-chip {"active" if c==code else ""}" href="/{c}/{route+"/" if route else ""}">{flag_svg(v["flag"])}<span>{v["short"]}</span></a>' for c,v in GEO.items())
    section_html=''.join(f'<section class="semantic-section"><div><span class="eyebrow">{escape(topic["label"].upper())}</span><h2>{escape(h)}</h2><p>{escape(p)}</p></div>{image_link(img,h) if i in (1,3) else ""}</section>' for i,(h,p) in enumerate(secs))
    faq_html=''.join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q,a in faqs)
    bread='' if not route else f'<div class="breadcrumbs"><a href="/{code}/">Stake Casino {escape(g["short"])}</a><span>/</span><span>{escape(topic["label"])}</span></div>'
    facts=f'''<div class="market-facts"><div><strong>Market</strong><span>{escape(g['name'])}</span></div><div><strong>Currency context</strong><span>{escape(g['currency'])}</span></div><div><strong>Odds context</strong><span>{escape(g['odds'])}</span></div><div><strong>Local sports</strong><span>{escape(g['sports'])}</span></div></div>'''
    body=f'''<main>{bread}<section class="geo-hero semantic-hero"><div class="geo-flag">{flag_svg(g['flag'])}</div><div><span class="eyebrow">{escape(g['name'].upper())}</span><h1>{escape(h1)}</h1><p>{escape(lead)} {escape(g['tone'])}</p><div class="hero-actions"><a class="primary" href="{AFF}" rel="sponsored">Register</a><a class="secondary" href="/{code}/login/">Stake login</a></div></div>{image_link(img,h1)}</section><nav class="geo-switch" aria-label="Country versions">{geo_links}</nav><section class="answer-box"><strong>Quick answer</strong><p>{escape(g['access'])} This page assigns the {escape(topic['intent'])} query to one canonical regional URL, so visitors reach a specific answer without competing duplicate pages.</p></section>{facts}{section_html}<section class="intent-map"><div class="section-head"><span>RELATED INTENTS</span><h2>Continue with a specific Stake question</h2><p>The links below continue from {escape(topic['label'])} to related regional questions for {escape(g['name'])}. Casino, account, payment and sports intents remain on distinct canonical pages.</p></div><div class="intent-grid">{related(code,route)}</div></section><section class="faq"><div class="section-head"><span>FAQ</span><h2>{escape(topic['label'])} questions for {escape(g['name'])}</h2></div>{faq_html}</section><section class="final-cta"><a href="{AFF}" rel="sponsored"><img src="/assets/stake-logo.png" alt="Stake"></a><div><h2>Open Stake for {escape(g['name'])}</h2><p>Continue through the approved destination and review the current {escape(topic['intent'])} options for {escape(g['name'])}.</p></div><a href="{AFF}" rel="sponsored">Register</a></section></main>'''
    return document(code,route,g,title,lead+f" Regional information is specific to {g['name']}.",body,faqs,img)

def game_page(code, slug, g, data):
    name,controls,action,outcome=data; route=f"games/{slug}"
    title=f"Stake {name} {g['short']}: how to play, controls and fairness"
    h1=f"{name} on Stake for {g['name']}"
    lead=f"A focused explanation of Stake {name} for {g['name']}, covering {controls}, the round sequence, mobile layout and result verification."
    secs=[
        (f"How Stake {name} works",f"{name} is a Stake Original built around {controls}. To begin, players {action}. The interface keeps the active setting beside the play area so the choice can be reviewed before a round starts."),
        ("Reading the round",f"During a round, {outcome}. Recent results appear separately from the current decision, which makes it easier to distinguish a completed outcome from a setting prepared for the next round."),
        ("Manual and automatic controls",f"Where automatic options are available, they repeat selected settings according to the controls shown on screen. Manual play gives direct control over each round. Neither mode changes the underlying result process described in the game information."),
        ("Fairness and history",f"Stake {name} includes access to round data and the applicable fairness information. A result should be checked with the values attached to that round rather than with a screenshot of another session."),
        (f"Playing {name} on mobile in {g['name']}",f"The responsive layout keeps the main {name} controls visible on {g['devices']}. Account access and cashier functions remain outside the game panel, reducing accidental changes while a round is being prepared."),
    ]
    faqs=[
        (f"What controls are used in Stake {name}?",f"The main interface uses {controls}."),
        (f"Can I play {name} on mobile in {g['name']}?",f"The responsive {name} screen works on supported mobile browsers and devices shown by the destination."),
        (f"Where can I verify a {name} result?",f"Open the {name} fairness or round information attached to the completed result inside the game."),
        (f"Does automatic play change the {name} result?",f"Automatic {name} controls repeat selected actions; they do not replace the outcome process described in the game information."),
    ]
    topic={"label":name,"intent":f"{name} game","title":title,"h1":h1,"lead":lead,"sections":secs,"faq":faqs}
    return topic_page(code,route,g,topic)

def document(code, route, g, title, desc, body, faqs, image):
    canon=DOMAIN+route_url(code,route)
    alts=''.join(f'<link rel="alternate" hreflang="{v["lang"]}" href="{DOMAIN}{route_url(c,route)}">' for c,v in GEO.items())
    alts+=f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}/en/">'
    social=f"{DOMAIN}/assets/social-{g['flag']}.png"
    clarity=f'(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","{CLARITY}");'
    return f'''<!doctype html><html lang="{g['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><meta name="description" content="{escape(desc)}"><meta name="robots" content="index,follow"><link rel="canonical" href="{canon}">{alts}<link rel="icon" href="/assets/favicon.png"><link rel="stylesheet" href="/assets/site.css?v=20261027-4"><meta property="og:type" content="website"><meta property="og:site_name" content="Stake Casino"><meta property="og:locale" content="{g['lang'].replace('-','_')}"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{social}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{escape(title)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(title)}"><meta name="twitter:description" content="{escape(desc)}"><meta name="twitter:image" content="{social}"><meta name="google-site-verification" content="SBZh4RxYekXJkos0IijQaEUM5zw0Arv3oBR4vxDcUwY"><meta name="msvalidate.01" content="0DE36A8DCEE7B75181435A6ED39F3AAC"><script type="application/ld+json">{schema(code,route,title,desc,faqs,g)}</script><script>{clarity}</script></head><body>{header(code,route,g)}{body}<footer><div><a href="{AFF}" rel="sponsored"><img src="/assets/stake-logo.png" alt="Stake"></a><p>Stake Casino information for {escape(g['name'])}.</p></div><div><a href="/{code}/casino/">Casino</a><a href="/{code}/originals/">Originals</a><a href="/{code}/sports/">Sportsbook</a></div><div><a href="/{code}/login/">Login</a><a href="/{code}/registration/">Registration</a><a href="/{code}/support/">Support</a></div></footer><div class="mobile-cta"><a href="{AFF}" rel="sponsored">Log in</a><a href="{AFF}" rel="sponsored">Register</a></div><script src="/assets/site.js" defer></script></body></html>'''

def write(rel, content):
    p=OUT/rel/"index.html"; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(content,encoding="utf-8")

for code,g in GEO.items():
    for route,topic in TOPICS.items(): write(route_url(code,route).strip('/'),topic_page(code,route,g,topic))
    for slug,data in GAMES.items(): write(f"{code}/games/{slug}",game_page(code,slug,g,data))

# Build branded country social cards from the existing brand asset. Pillow is available in the build image used for this project.
try:
    from PIL import Image, ImageDraw, ImageFont
    font_paths=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf"]
    fp=next((x for x in font_paths if Path(x).exists()),None)
    for code,g in GEO.items():
        im=Image.new("RGB",(1200,630),(5,29,38)); d=ImageDraw.Draw(im)
        d.rounded_rectangle((60,55,1140,575),radius=42,fill=(10,43,54),outline=(33,224,143),width=4)
        logo=Image.open(OUT/"assets/stake-logo.png").convert("RGBA"); logo.thumbnail((300,120)); im.paste(logo,(100,95),logo)
        f1=ImageFont.truetype(fp,62) if fp else ImageFont.load_default(); f2=ImageFont.truetype(fp,34) if fp else ImageFont.load_default()
        d.text((100,270),f"Stake Casino {g['short']}",font=f1,fill=(244,247,249))
        d.text((100,365),"Games, login, sportsbook and payments",font=f2,fill=(180,198,205))
        d.rounded_rectangle((100,455,390,525),radius=18,fill=(33,224,143)); d.text((155,472),"Open Stake",font=f2,fill=(2,24,31))
        im.save(OUT/f"assets/social-{g['flag']}.png",optimize=True)
except Exception as exc:
    print("Social card generation skipped:",exc)

# Append semantic layouts once.
css=OUT/"assets/site.css"; s=css.read_text(encoding="utf-8")
marker="/* semantic-v4 */"
if marker not in s:
    s += '''\n/* semantic-v4 */
.semantic-hero{margin-top:28px}.geo-switch{display:flex;gap:12px;max-width:1180px;margin:18px auto 8px;padding:0 22px}.geo-chip{display:flex;align-items:center;gap:9px;padding:10px 14px;border:1px solid #284e5b;border-radius:14px;background:#0b2a35;color:#dce7eb}.geo-chip svg{width:30px;height:22px;border-radius:4px}.geo-chip.active{border-color:#21e08f;background:#103b3c}.answer-box{max-width:1136px;margin:22px auto;padding:24px 28px;border-left:4px solid #21e08f;border-radius:0 18px 18px 0;background:#0d303c}.answer-box strong{display:block;color:#21e08f;margin-bottom:8px}.answer-box p{margin:0;color:#d8e2e6;line-height:1.7}.semantic-section{max-width:1136px;margin:26px auto;padding:34px;display:grid;grid-template-columns:minmax(0,1fr);gap:26px;border:1px solid #244854;border-radius:22px;background:#092832}.semantic-section:has(.semantic-image){grid-template-columns:minmax(0,1fr) minmax(300px,.78fr);align-items:center}.semantic-section h2{font-size:clamp(1.65rem,3vw,2.4rem);margin:8px 0 14px}.semantic-section p{font-size:1.05rem;line-height:1.82;color:#bacbd1;margin:0}.semantic-image img{width:100%;height:auto;max-height:360px;object-fit:contain;background:#071f29}.intent-map{max-width:1180px;margin:70px auto;padding:0 22px}.intent-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.intent-card{display:flex;flex-direction:column;gap:7px;padding:22px;border:1px solid #28505e;border-radius:16px;background:#0d303c;color:#fff}.intent-card span{color:#abc0c8;font-size:.93rem;line-height:1.45}.intent-card:hover{border-color:#21e08f;transform:translateY(-2px)}
.market-facts{max-width:1136px;margin:18px auto 30px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.market-facts>div{display:flex;flex-direction:column;gap:6px;padding:18px 20px;border:1px solid #244854;border-radius:16px;background:#082630}.market-facts strong{color:#21e08f}.market-facts span{color:#c3d1d6;line-height:1.55}
@media(max-width:760px){.semantic-hero{margin-top:0}.geo-switch{overflow-x:auto;padding:0 16px 8px}.geo-chip{flex:0 0 auto}.answer-box{margin:18px 16px;padding:20px}.market-facts{grid-template-columns:1fr;margin:16px}.semantic-section,.semantic-section:has(.semantic-image){grid-template-columns:minmax(0,1fr);margin:16px;padding:22px}.semantic-section p{font-size:1rem;line-height:1.72}.semantic-image{order:-1}.semantic-image img{max-height:none;object-fit:contain}.intent-map{margin:48px auto;padding:0 16px}.intent-grid{grid-template-columns:1fr}.geo-hero.semantic-hero{padding-left:20px;padding-right:20px}.geo-hero.semantic-hero>.image-link{width:100%;overflow:hidden}.geo-hero.semantic-hero>.image-link img{width:100%;height:auto;object-fit:contain}}
'''
    css.write_text(s,encoding="utf-8")

# Rebuild sitemap from every indexable canonical page and include lastmod.
urls=[]
for p in OUT.rglob("index.html"):
    rel=p.parent.relative_to(OUT).as_posix()
    if rel in (".","404"): continue
    t=html.fromstring(p.read_text(encoding="utf-8"))
    can=t.xpath('//link[@rel="canonical"]/@href')
    robots=' '.join(t.xpath('//meta[@name="robots"]/@content')).lower()
    if can and "noindex" not in robots: urls.append(can[0])
urls=sorted(set(urls))
lastmod = date.today().isoformat()
sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{lastmod}</lastmod><changefreq>weekly</changefreq></url>\n' for u in urls)+'</urlset>'
(OUT/"sitemap.xml").write_text(sitemap,encoding="utf-8")
pt_home=OUT/"pt"/"index.html"
if pt_home.exists():
    page_text=pt_home.read_text(encoding="utf-8")
    reference='<section class="semantic-section"><div><span class="eyebrow">COMPARAÇÃO</span><h2>Alternativas de cassino no Brasil</h2><p>Disponibilidade, suporte e métodos de pagamento precisam ser verificados para cada plataforma. Para ampliar a comparação, consulte a análise de <a href="https://betano.social/pt-br/alternativas-betano/">alternativas à Betano</a>.</p></div></section>'
    pt_home.write_text(page_text.replace("</main>",reference+"</main>",1),encoding="utf-8")

print(f"Semantic upgrade complete: {len(urls)} canonical URLs")
