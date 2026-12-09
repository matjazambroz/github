T, F = 'At a glance', 'Frequently asked questions'
ARTICLES = [
 dict(path='/znanje/lokalizacija-mobilnih-aplikacij', tldr_h=T, faq_h=F,
  tldr=['Localizing a mobile app is more than translating strings: it adapts the whole experience: interface, store listings, screenshots, notifications and help.',
        'Strings must be separated from code (.strings, .xml, .json); avoid concatenating strings in code, because grammar will not match in languages such as Slovenian.',
        'The App Store and Google Play listing affects downloads and discovery, so it must be localized as SEO content, not merely translated.',
        'After localization, linguistic testing in the actual app is recommended: line breaks, context and text length.'],
  body=[
   ('Why localize a mobile app', [
     'Users download apps in their own language. Localizing a mobile app is not just translating strings but adapting the whole experience to the target market. An app that is understandable right after installation gets more activations and retains users longer. An app that stays in a foreign language loses users on the very first screen.',
     'In mobile apps space is limited and user attention is short. Every string must therefore be concise, clear and suited to a small screen. This is demanding for the translator too: the text must be precise and short at the same time.']),
   ('What we localize', [
     ('ul', ['user interface strings: buttons, menus, notifications and error messages;',
             'App Store and Google Play listings, keywords and screenshots;',
             'splash screens, icons and graphics containing text;',
             'email, push notifications and in-app messages;',
             'help content, FAQs and onboarding instructions;',
             'legal texts: terms of use, privacy policy and permission notices;',
             'payment screens, subscriptions and in-app purchase descriptions.'])]),
   ('Preparing the code', [
     'Strings must be separated from code, in files such as .strings and .stringsdict (iOS), .xml (Android), .json or .arb (Flutter). Avoid concatenating strings in code: a sentence assembled from parts (“You have” + number + “messages”) does not work in languages like Slovenian, where case and the dual form change with the number. Use strings with placeholders and the plural rules your system supports.',
     'Slovenian has a dual and several plural forms, so “1 message”, “2 messages”, “3 messages”, “5 messages” require four variants. If the app provides only singular and plural, this must be fixed before translation. The same goes for gender: in many languages verbs and adjectives agree with the user’s gender, which requires carefully designed texts (e.g. neutral wording).',
     'Longer texts must also be anticipated: a button that is five characters long in English can be twice as long in Slovenian or German. The interface should adapt to the text length, not the other way around.']),
   ('Store listings and discovery', [
     'An app’s store listing is also search content. The title, subtitle, keywords and description affect when the app appears in search. We therefore do not translate the listing literally but adapt it to the words users in the target language actually search for. This is a separate task that is often more important than translating the internal strings.',
     'A special constraint is length: the App Store title has 30 characters, the subtitle has similarly limited space and the keyword field 100 characters. In this space the translator must convey the essence and use the right term.',
     'Screenshots are often the first contact with the user. The text on them must be localized, and sometimes the choice of scenes or examples changes to better suit the target culture.']),
   ('Notifications and communication', [
     'Push notifications have even more constraints: short text, often without context, which the user must understand instantly. Tone matters: text that is too pushy repels the user, text that is too cold fails to engage. We recommend setting the tone and frequency of notifications for each market separately, as habits differ.',
     'Legal texts (privacy policy, terms, permission notices) must meet store and legislative requirements. The translator takes care of the language and a lawyer of the content.']),
   ('Testing', [
     'After localization we recommend linguistic testing in the actual app. We check whether strings display correctly, whether they fit the context and whether the text length suits the screens. Testing reveals errors that cannot be noticed when translating from a spreadsheet: truncated buttons, incorrect plural forms, mixed languages and missing strings.',
     'It makes sense to repeat testing before every major release. If you support several devices (phone, tablet), we check those as well.']),
   ('Common mistakes', [
     'The first mistake is translation without context: the string “Open” could be a verb or an adjective and the translator cannot know which meaning applies. The second is hard-coded text that is not in the string files and so stays untranslated. The third is a forgotten part of the experience: system notifications, server error messages, email after purchase. The fourth is the lack of a process, so new strings remain untranslated after a release.']),
   ('Continuous updates', [
     'Mobile apps are updated often, so localization is a process, not a one-off task. New features bring new strings, new notifications and new store descriptions. With translation memory and repository integration only new words are translated, and the turnaround is short enough not to hold up a release.']),
   ('How to start', [
     'Send the string export files, screenshots or access to a test build, the list of languages and a description of the target audience. We prepare a glossary, translate the strings and store listings and, where needed, run testing. For frequently updated apps we set up a continuous flow in which only new strings are translated.'])],
  faq=[('Which file formats do you support?', 'iOS (.strings, .stringsdict, .xcstrings), Android (.xml), Flutter (.arb), JSON, XLIFF, PO and other standard formats.'),
       ('Do you also translate App Store and Google Play listings?', 'Yes. We adapt listings to the target language and search behavior and respect the length limits.'),
       ('How do you handle plural forms in Slovenian?', 'Slovenian has a dual, so we prepare four plural forms where needed. We recommend using plural rules in code.'),
       ('Do you test in the app?', 'Yes. Linguistic testing is done by a speaker of the target language who checks line breaks, meaning and fit with the screen.')]),

 dict(path='/znanje/lokalizacija-spletnih-aplikacij-in-saas', tldr_h=T, faq_h=F,
  tldr=['SaaS companies grow by entering new markets; localization is not a one-off task but a continuous process.',
        'Continuous flow: connection to the repository or a localization platform, automatic detection of new strings, translation memory and agreed deadlines.',
        'The translator must see the string in context: screenshots and string descriptions significantly improve quality.',
        'After localizing the app you also need localized support: FAQs, help articles and reply templates.'],
  body=[
   ('Why SaaS localization is a process, not a project', [
     'SaaS companies live on international growth. But localizing a web application is a process, not a one-off task: the product is updated constantly and translations must keep up. If translation runs as a project launched with every major release, it quickly happens that part of the app is translated and part is not, and users get a mix of languages.',
     'It therefore makes sense to build localization into the development workflow, so a new string is translated right after it appears in code, not weeks later.']),
   ('Continuous localization', [
     ('ul', ['a connection to the repository (Git) or a localization platform, so translators receive new strings without manual handover;',
             'automatic detection of new and changed strings;',
             'translation memory and a termbase for consistency across strings, documentation and support;',
             'an agreed turnaround for translating new strings (e.g. 24 to 48 hours);',
             'automatic checks: missing variables, tag differences, length overruns;',
             'display of the translation in a test environment before release.']),
     'The most common approach is that the developer pushes strings to the repository, the localization platform picks them up and notifies translators, who translate them, and the translations return as a pull request. For the developer this means no manual work, and for the translator a clear task with the right context.']),
   ('Quality in context', [
     'The translator must see the string in context: where it appears, what surrounds it and what the user has just done. Screenshots and string descriptions significantly improve quality. The string “Save” may be a save button, a section title or part of a sentence; each case requires a different translation.',
     'We therefore recommend that developers add short comments for translators in code, or that the localization platform captures screenshots automatically. Investing in context is cheaper than fixing errors after release.',
     'For SaaS products, rules for plurals, gender and date format also matter. If a date is generated in code, it must respect the user’s locale settings; otherwise the output is wrong even though the texts are correct.']),
   ('Product terminology', [
     'Every SaaS product has its own vocabulary: names of features, roles, plans and settings. These terms appear in the interface, documentation, email, marketing and support. If a feature is called “Dashboard” in the interface and “Control panel” or “Overview board” in the documentation, users do not know whether it is the same thing.',
     'Before starting we therefore prepare a glossary and use it in all content. For feature names a decision must be made: do they stay in English (as a brand) or get translated? Once decided, it applies everywhere.']),
   ('Common mistakes in SaaS localization', [
     'The first mistake is localizing at the end of development: when the product is already designed, it turns out that screens cannot handle longer text, strings are assembled from parts and dates are not localized. Fixing this is more expensive than designing correctly at the start. The second mistake is translating too literally: developer jargon (“workspace”, “seat”, “tenant”) can be incomprehensible to users who are not developers.',
     'The third mistake is inconsistency between product and marketing: the website talks about “packages”, the product about “plans”, the invoice about “subscriptions”. The user does not know whether it is the same thing. The fourth mistake is neglecting automated email and notifications, which are often the first contact with the product after sign-up.',
     'The fifth mistake is the absence of testing. When a translated string first appears in the product, a lot shows up: truncated buttons, wrong plural forms, mixed languages. We therefore recommend publishing translations first in a test environment and reviewing them before they go to production.']),
   ('Multilingual support', [
     'After localizing the app you also need localized user support: FAQs, help-center articles, reply templates and email notifications. A user who uses the app in their own language expects support to be available in it too. If they must talk in a foreign language, they feel the company does not take them seriously.',
     'You can use translation memory for support too: answers that repeat often are translated once and used across all channels.']),
   ('Compliance and security', [
     'For SaaS products compliance matters too: the privacy policy, terms of use, data processing agreements and security notices must be in the languages in which you market the product. A user in the EU has the right to understand how their data is processed. The translation must be consistent with the original and a lawyer must confirm the content.',
     'Confidentiality is also important in translation: translators must not have access to customer data. We work only with strings and product content, not with user data.']),
   ('Business impact of localization', [
     'Localization is measured not in words but in results: more sign-ups, a higher activation rate, fewer support requests and better user retention. We recommend tracking these indicators by language after localization to find out which areas still need improvement. The data helps decide whether it is worth adding a new language or upgrading an existing one.']),
   ('How to start', [
     'Tell us which repository or platform holds the strings, which languages you want and the expected volume of new strings. We prepare a glossary, a pilot translation and a proposed workflow. Once agreed, we can start the continuous flow in which translators receive only new or changed strings.'])],
  faq=[('Which localization platforms do you work with?', 'Popular platforms (e.g. Crowdin, Lokalise, Phrase, Smartling) or directly via a Git repository and export formats.'),
       ('How quickly do you translate new strings?', 'Usually within 24 to 48 hours, faster for urgent strings. We agree the turnaround in advance.'),
       ('Do you also translate documentation and user help?', 'Yes. Documentation, help articles and email use the same glossary and memory as the interface.'),
       ('How do you ensure the translator understands the context?', 'With screenshots, string descriptions and access to a test environment. We also ask for code comments on ambiguous strings.')]),

 dict(path='/znanje/lokalizacija-video-vsebin', tldr_h=T, faq_h=F,
  tldr=['Video is today’s main content format; for a foreign audience you have two options: subtitles or dubbing.',
        'Subtitles are the fastest and cheapest option but have limits on character count and reading speed.',
        'Dubbing pays off for ads and content where the picture matters more; the translation is adapted to the length and rhythm of speech.',
        'Process: transcript, time-coded translation, language review, export (SRT/VTT) or preparation of a recording script.'],
  body=[
   ('Subtitles or dubbing: what to choose', [
     'Video is today’s main content format. For a foreign audience you have two options: subtitles or dubbing. Both require professional translation but differ greatly in price, turnaround and effect. The choice depends on the type of content, the audience and the budget.',
     'Subtitles suit most business and learning content: presentations, training, interviews, webinars. Dubbing pays off for ads, animated content and products aimed at audiences who do not read subtitles (children, some older groups, some markets).']),
   ('Subtitles', [
     ('ul', ['the fastest and cheapest option;',
             'a limit on characters per line (usually around 42) and reading speed (up to about 17 characters per second);',
             'the translation must be shorter than the original but complete in meaning;',
             'time-coding (in/out) must follow speech and cuts in the picture;',
             'distinction between subtitles for viewers and subtitles for the deaf and hard of hearing, which also include descriptions of sounds.']),
     'A subtitle is not a literal transcription of speech. The viewer reads it together with the picture, so it must be condensed, clear and split into meaningful units. The translator must decide what to omit (repetition, fillers, minor details) so there is time for the essentials.',
     'For accessibility subtitles are often mandatory: some legislation (e.g. for public institutions) requires subtitles for the deaf and hard of hearing. Subtitles also help viewers who watch video without sound and are useful for search engines.']),
   ('Dubbing', [
     'Subtitles suit most business and learning content. Dubbing pays off for ads and content where the picture matters more: the translation is adapted to the length and rhythm of speech to match lip movement (lip-sync) or at least the length of lines. In dubbing the translator writes the text the actor will speak, so the language must be natural and the rhythm right.',
     'Dubbing requires more steps: translating and adapting the script, choosing voices, studio recording, editing and quality control. It is therefore more expensive and longer than subtitles. A cheaper alternative is voice-over, in which the original speech is partly audible under the translated voice, which is common for documentary and educational content.']),
   ('Process', [
     'The process is usually as follows: transcript of the original (if there is no script), time-coded translation, language review, export in SRT or VTT format, or preparation of a script for recording. For web publishing SRT, VTT and SBV are common, and for television and cinema stricter formats.',
     'If you have a script, work is faster and more accurate. If not, we first prepare a transcript that you can confirm. The transcript is also a useful product in itself: from it you can prepare text for a web page or an article.',
     'The final review is done by someone who sees the video with the subtitles, since only that shows whether the reading speed is right or a subtitle covers an important part of the picture.']),
   ('When to choose what: examples', [
     'A company prepares a series of training videos for employees in foreign branches. The videos are long, the content is informational and often updated. Subtitles are the obvious choice: they are fast, cheaper and allow updates without re-recording. A company prepares a short ad for television or social media aimed at a general audience. Here it is worth considering dubbing or re-recording in the target language, because an ad should not require reading.',
     'For product presentations in which a speaker explains in front of a camera, subtitles are usually enough. For animated explainer videos dubbing is often simpler, because there are no faces to sync. For documentary and educational content voice-over is used.',
     'In any case, it is good to prepare the video so that it can be localized: a clean audio track separate from music, text on layers and space for subtitles.']),
   ('Graphics and text in the picture', [
     'Video often contains text in the picture: titles, speaker names, charts, screen recordings. These texts must be translated or replaced. If source files are available (After Effects, Premiere), the text is replaced there; if not, an overlay is added or the subtitle is adapted. When planning a video for several languages it helps to leave text on a separate layer from the start.']),
   ('Accessibility and search engines', [
     'Subtitles and transcripts are not only translation but also accessibility and visibility. Deaf and hard-of-hearing viewers need them, and search engines read them and use them for ranking. If you publish a video with text in several languages, users searching in different languages can find it too. This is a useful side effect of video localization.']),
   ('Common mistakes', [
     'The most common mistake is subtitles that are too long, which the viewer cannot read. The second is misaligned time-coding, so a subtitle runs ahead or lags. The third is wrong segmentation: a sentence split into two subtitles at an unsuitable place. The fourth is inconsistent terminology across videos in the same series.']),
   ('How to start', [
     'Send the video or a link, the script (if there is one), target languages and intended use. We propose a solution (subtitles, dubbing or voice-over) and prepare a quote with deadline and price. For video series we set up a glossary and style guide so subtitles are consistent.'])],
  faq=[('Which is cheaper: subtitles or dubbing?', 'Subtitles are much cheaper and faster. Dubbing pays off for ads and content for audiences who do not read subtitles.'),
       ('In which formats do you deliver subtitles?', 'SRT, VTT, SBV and other standard formats; embedded in the video if needed.'),
       ('Do you prepare subtitles for the deaf and hard of hearing?', 'Yes. They also include descriptions of sounds and speakers.'),
       ('Do I need a script?', 'Not necessarily. If you do not have one, we prepare a transcript that you can confirm.')]),

 dict(path='/znanje/medicinska-terminologija-slovenscina', tldr_h=T, faq_h=F,
  tldr=['Slovenian medical terminology is a mix of Latin terms, established Slovenian names and new terms still taking shape.',
        'A text for doctors uses professional terminology; a text for patients must be understandable, so the same content needs a completely different translation.',
        'In longer documents and series we use termbases so that concepts do not change between sections.',
        'Healthcare texts are translated by translators with medical knowledge and, where needed, expert review.'],
  body=[
   ('Why Slovenian medical terminology is a special challenge', [
     'Slovenian medical terminology is a special mixture: Latin terms, established Slovenian names and new terms still taking shape. The translator must navigate it: know when to use a Latin term, when a Slovenian equivalent, when an English term the profession has already accepted, and when to adapt the text for a layperson.',
     'In addition, medicine changes fast. New drugs, techniques, diseases and diagnostic procedures bring new terms every year that Slovenian has not yet finally adopted. The translator must therefore follow terminology sources and professional discussions, not just dictionaries.']),
   ('Three sources of terminology', [
     ('ul', ['Latin terms that are retained in professional use (e.g. appendix, femur, musculus);',
             'established Slovenian names (slepič, stegnenica, mišica) that are also used in everyday speech;',
             'terminology sources: medical dictionaries, termbases (e.g. Evroterm and the ZRC SAZU databases), as well as official texts such as summaries of product characteristics.']),
     'When choosing a term we consider three questions: who will read the text, how the term is established in the profession and whether a regulation or standard requires it. The translator does not create new terms where suitable ones exist, but must not blindly use outdated ones either.']),
   ('Who the text is for', [
     'A text for doctors uses professional terminology; a text for patients must be understandable. The same content requires a completely different translation. We write patient instructions in plain language, without unnecessary technical terms, and explain on first mention those that cannot be avoided. For professional articles and clinical reports there are no explanations, as they would be superfluous.',
     'It is also important that the translation does not change the strength of a statement. If the original says “probably causes”, the translation must not say “causes”. In medicine degrees of certainty are part of the content, not of style.',
     'Particular attention goes to names of drugs and active substances: we use international nonproprietary names (INN) and registered names in line with official sources, not our own solutions.']),
   ('Consistency', [
     'In longer documents and document series we use termbases so that concepts do not change between sections and documents. If one part translates a term as “heart failure” and another as “cardiac insufficiency”, the reader may think they are different conditions. In clinical trials, medicine leaflets and medical records such inconsistencies are especially harmful.',
     'With clients we build glossaries confirmed by the client’s expert. With new projects the glossary grows and approved terms are used in all documents.']),
   ('Differences between Slovenian and other languages', [
     'Medical terms in other languages (e.g. English) often rely heavily on Latin or Greek, while Slovenian uses more native coinages. Some terms have several equivalents in Slovenian, depending on the field or institution. In such cases we choose the term used by the target profession or client and use it consistently.',
     'Abbreviations are a particular feature: many English abbreviations (e.g. MRI, ECG) are also used in Slovenian, while some have Slovenian versions (MR, EKG). The translator must know which form is established in a given profession.']),
   ('Common mistakes in translating medical texts', [
     'The most common mistake is false friends: English “medication” is not “medikacija” in every sense, “evidence” is not “evidenca”, “sensitive” is not always “senzibilen”. The second is using terms that doctors use in conversation but that are not suitable in writing. The third is inconsistency between terms in the title, text and summary. The fourth is confusing the type or stage of a disease through poor knowledge of classifications (e.g. ICD).',
     'We are especially careful with dosages, units and routes of administration: an error here can have serious consequences. We therefore check all numbers and units once more in an independent review.',
     'When translating into Slovenian, the distinction between genders and forms that English does not have also matters, so neutral or appropriate forms must be chosen when describing patients and doctors.']),
   ('Who translates medical texts', [
     'Medical texts are translated by translators with medical knowledge or experience in the field and, where needed, reviewed by an expert (a doctor or pharmacist). Every project undergoes independent review and terminology checking. We ensure quality under ISO 9001 and ISO 17100.',
     'Confidentiality is extremely important for healthcare texts, as they contain personal health data. We have confidentiality agreements with all translators and process files in a controlled environment.']),
   ('Sources and keeping knowledge current', [
     'Medical translators follow termbases, professional journals and official documents (e.g. summaries of product characteristics approved by regulators). When new terms appear, we record them in the glossary together with the source and date, so it can later be checked why a particular term was chosen.']),
   ('How to start', [
     'Send the text, state the audience (professionals, patients, regulators) and the target language. If you have a glossary or previous translations, attach them. After receiving the information we prepare a quote with deadline and price within one working day.'])],
  faq=[('Do you also translate for patients?', 'Yes. We translate patient texts in plain, understandable language and explain technical terms on first mention.'),
       ('Do you use Latin or Slovenian terms?', 'It depends on the audience and established use. In professional texts we keep Latin terms where customary, and in patient texts we use Slovenian names.'),
       ('How do you ensure consistent terminology?', 'With a termbase confirmed by the client and translation memory.'),
       ('Are medical translations reviewed by an expert?', 'Where needed, yes. For more demanding texts we include expert review by a doctor or pharmacist.')]),
]
