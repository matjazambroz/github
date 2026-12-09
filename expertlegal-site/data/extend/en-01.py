T, F = 'At a glance', 'Frequently asked questions'
ARTICLES = [
 dict(path='/znanje/api-dokumentacija-prevod', tldr_h=T, faq_h=F,
  tldr=['Descriptions, guides and explanations are translated; names of methods, parameters, endpoints and code examples stay unchanged.',
        'Translation is done directly in repository files (Markdown, MDX, OpenAPI), so syntax and links are not broken.',
        'Without a style guide and glossary, terminology drifts between documents; agree on both before work starts.',
        'Localized documentation reduces the load on support and makes the first step with your product easier for developers.'],
  body=[
   ('Why localize developer documentation', [
     'API and SDK documentation is often the first thing a developer sees, before even trying the product. If it is written only in English, that is rarely an obstacle for experienced engineers in most markets, but it is an obstacle for smaller teams, public-sector buyers, students and companies whose development teams are split across languages. Localized documentation therefore does not replace the English version; it widens the circle of people who start using your product at all.',
     'A second reason is support. When instructions for onboarding, authentication or error handling are understandable in the reader’s native language, your technical support has fewer questions to resolve. For products aimed at the public sector or regulated industries, localized documentation is sometimes also a tender requirement.',
     'Documentation is not marketing copy. The reader uses it as a reference: looking for one specific parameter, copying an example and checking what happens on an error. The translation must therefore be precise, consistent and verifiable, not “pretty”.']),
   ('What is translated and what stays unchanged', [
     'The basic rule is simple: what is for the computer stays; what is for the human is translated. In practice there are many borderline cases, so it makes sense to write the rules down before the translator opens the first file.',
     ('ul', ['descriptions, guides, explanations and error messages (when meant for the reader) are translated;',
             'names of methods, classes, parameters, endpoints, JSON keys and values in requests are kept;',
             'code examples stay unchanged, while comments inside them are translated carefully and only if so agreed;',
             'terminal commands, file paths and package names are not translated, but the explanation next to them is;',
             'screenshots are replaced with localized ones where needed; otherwise a caption and description in the target language are added.']),
     'Error messages are a special problem. If the same message is part of both the product and the documentation, the translation must be identical in both, otherwise the developer will search for text that never appears in the product. That is why error-message translation is aligned with user-interface localization where it exists.']),
   ('Technical workflow', [
     'Documentation usually lives in a repository, as Markdown or MDX files, OpenAPI/Swagger descriptions or in static-site generators. Translation is done directly in these files or via export in standard formats, preserving syntax, indentation, links and anchors. The translation tool marks code blocks and tags as protected content so they cannot be changed accidentally.',
     'For frequently updated documentation, translation memory is crucial. When one paragraph changes in English, only that paragraph needs translating, not the whole page. This shortens turnaround and reduces cost while ensuring that a sentence appearing in ten places is translated the same way in all ten.',
     'The most practical model is continuous localization: the development team publishes a change, the translation team receives only the changed strings, and the translation returns as a pull request. That way translation does not become a bottleneck at release time. It also helps to decide which pages are “mandatory” for translation at release and which may lag a few days.']),
   ('Terminology and style guide', [
     'Part of IT terminology is not translated in Slovenian (deploy, commit, endpoint, token), while part has established equivalents. The boundary is not always clear and differs between companies, communities and even between developers. That is why the most important step before translation is agreeing a glossary.',
     'A good style guide for developer documentation contains: a list of terms that stay in English; a list of agreed target-language equivalents; the way the reader is addressed (informal or formal); rules for writing code, numbers and dates; and instructions on how abbreviations are handled. The guide starts with ten to twenty terms and grows together with the documentation.',
     'How to address the reader is a decision many companies skip and then regret halfway through the documentation. In developer communities the informal or impersonal form is usually more natural, while documentation for the public sector or banks uses the formal one. What matters is that the choice is single and consistent.']),
   ('Quality and verification', [
     'For technical documentation, language proofreading is not enough. The translation must be read by someone who understands what the code does and checks that the description matches actual behavior. Our process therefore combines a translator with technical background and a post-translation review in which we check links, anchors, formatting and compliance with the glossary.',
     'Literal translations should also be avoided, as in technical text they are often misleading. A sentence that is clear in English can become incomprehensible in translation if the word order is preserved. The goal is for the developer to understand what to do without guessing.']),
   ('How to prepare the project', [
     'Before the first translation, prepare: access to the repository or an export of the documentation, a list of pages by priority, an existing glossary (if any) and a contact developer who can answer technical questions. It is also good to decide who approves the final translation and within what time.',
     'Based on this information we prepare a quote with a deadline and price. For large documentation sets we recommend a pilot translation of a few pages, on which we align style and terminology before translating the whole.'])],
  faq=[('Are code examples translated too?', 'The code itself is not translated. The explanation next to the example and, by agreement, the comments in the code are translated. Names of variables, functions and keys stay the same so the example still works.'),
       ('In which formats can you translate documentation?', 'We work directly in Markdown, MDX, YAML/JSON, OpenAPI and HTML files and in exports (XLIFF, PO). We protect code blocks and tags so translation does not change them.'),
       ('How do you handle English terms that developers also use in Slovenian?', 'We build a glossary that determines for each term whether it stays in English or gets a Slovenian equivalent. On first mention we can additionally explain it in parentheses.'),
       ('How often can the documentation be updated?', 'For regularly changing documentation we use translation memory: only changed text is translated, and the deadline and price are proportional to the change.')]),

 dict(path='/znanje/avtomobilska-industrija-prevod', tldr_h=T, faq_h=F,
  tldr=['Automotive suppliers work to IATF 16949 and tools such as APQP, FMEA, PPAP, MSA and SPC; the translation must know this terminology.',
        'Abbreviations are generally kept and explained on first mention, so the documentation is also understood on the shop floor.',
        'Work instructions and audit reports have short deadlines; translation memory shortens turnaround and ensures consistency between series.',
        'Wrong terminology in a control plan or instruction can mean a rejected batch or a nonconformity at audit.'],
  body=[
   ('Why automotive documentation is a special case', [
     'The automotive industry is one of the most standardized sectors. Suppliers working with German, French, Italian or American vehicle manufacturers must demonstrate that their processes meet customer requirements and the IATF 16949 quality standard. The evidence takes the form of documents: quality plans, risk analyses, control plans, work instructions and audit reports. All of these often have to be available in several languages: the customer’s language, the production language and the supervisor’s language.',
     'Translation in this industry is therefore not an administrative task. An error in a work instruction can cause incorrect assembly, and an inconsistency in a control plan can cause a nonconformity at audit. The translator must understand the process, not just the words.']),
   ('Which documents we translate', [
     ('ul', ['quality documentation: quality plans, FMEA (failure mode and effects analysis), PPAP documentation, control plans and measurement system analyses (MSA);',
             'technical drawings, material specifications and supplier specifications;',
             'work instructions for production, assembly and final inspection;',
             'audit reports, nonconformity reports and corrective actions (8D);',
             'safety and environmental documentation and handling instructions for components;',
             'supplier contracts, quality agreements and general purchasing terms.']),
     'Nonconformity reports and corrective actions are especially sensitive. These texts have legal and commercial weight: the customer reads in them whether the supplier understood and eliminated the root cause. An ambiguous translation can worsen the supplier’s rating.']),
   ('Abbreviations, standards and terminology', [
     'The industry is full of abbreviations (APQP, PPAP, FMEA, MSA, SPC, PPM, OEE), which are generally not translated. They are kept and explained on first mention in a document so that those who do not know them also understand. For some abbreviations there are established Slovenian equivalents (e.g. failure mode and effects analysis), which we use where the customer or industry practice expects them.',
     'The distinction between German, English and French terminology is also important. German manufacturers often use their own designations, which English documents adopt and Slovenian ones adapt. To make the translation consistent, we build a glossary before work starts, together with the customer or the client’s quality department.',
     'Units, tolerances and number notation in technical documents must not change. The decimal comma, thousands spacing and tolerance notation (±) must suit the target market, while the values remain untouched.']),
   ('Traceability of documents', [
     'In the automotive sector it is important that every document can be linked to a specific version, batch and product. Translation must therefore not change document numbers, revision marks, part codes and other identifiers. On delivery we always return the translation in the same format as the original, with the same table structure, numbering and chapter order, so comparison with the original is easy.',
     'During audits the customer often requires proof that work instructions are available in the workers’ language. Translated instructions therefore get the same version number as the original, and with each change of the original the translation is updated. This requires a process that recognizes changes and translates only them; with our translation memory this can be done without retranslating the entire document.',
     'If a supplier develops new products, it makes sense to prepare a common glossary for the whole product documentation: from specification through quality plan to work instructions. That way the terms used by development match those in production and quality.']),
   ('Speed and consistency', [
     'Production deadlines are short. The customer demands PPAP documentation by a given date, the work instruction must be available when the series starts, and a correction after an audit has a deadline that cannot be extended. An established process and translation memory enable translation of a work instruction or audit report within a few days, and urgent parts even faster.',
     'Translation memory is even more important for repetitive documents. Work instructions for different products contain many identical sentences, so they are translated once and then reused across all similar documents. Besides speed this brings consistency: the same procedure is described identically in all instructions.']),
   ('Quality and confidentiality', [
     'Translations in the automotive sector usually contain data that is a trade secret for the client: technical drawings, process parameters and prices. We conclude a confidentiality agreement with the client and restrict file access to translators working on the project. Our quality system is based on ISO 9001 and ISO 17100.',
     'We ensure translation quality with a process that includes a translator experienced in the industry, an independent review and a final terminology check against the glossary. In larger projects the customer’s feedback is returned to the glossary and memory, so each next translation is better than the previous one.']),
   ('How to approach translating documentation for a foreign customer', [
     'Before sending documentation, check in which language the customer requires the official version, whether work instructions for production must also be translated, and which documents must be available at audit. Collect the customer’s supplier guidelines and existing glossaries. Then send the documents with the deadline and target language, and within one working day we prepare a quote.'])],
  faq=[('Do you also translate PPAP documents and control plans?', 'Yes. We translate all standard quality documents, including FMEA, PPAP, control plans, 8D reports and audit reports. We preserve formatting (tables, forms).'),
       ('What do you do with abbreviations such as APQP or SPC?', 'We keep abbreviations and explain them on first mention. That way readers who do not know them understand them, and the customer finds the terms they expect.'),
       ('How fast can you translate work instructions?', 'Usually within a few working days, and urgent instructions faster by agreement. The deadline depends on volume and how much of the text repeats.'),
       ('Is the documentation confidential?', 'Yes. We have confidentiality agreements with all translators and, if needed, we also sign an agreement with your company.')]),

 dict(path='/znanje/bancna-in-zavarovalniska-dokumentacija', tldr_h=T, faq_h=F,
  tldr=['Loan agreements, policies and prospectuses are regulated texts: a term such as “effective interest rate” has a precisely defined meaning.',
        'Documents for investors and policyholders must follow supervisory requirements and European regulation (e.g. KID, mandatory risk warnings).',
        'The translation must not change the scope of cover, conditions or liability; where in doubt, correspondence with the original is checked.',
        'For legal validity a certified court translation is sometimes required; check this before ordering.'],
  body=[
   ('Why banking and insurance are demanding translation fields', [
     'Banking and insurance are among the most regulated industries. The text of a loan agreement, insurance policy or investor prospectus is not just a message; it defines rights and obligations: what the interest rate is, when an instalment falls due, what the insurance covers and what it does not. Translation therefore requires knowledge of financial instruments, regulation and terminology, as well as a feel for how legal text is written in the target language.',
     'The difficulty is that legal systems differ. The same term can have a different scope in two countries, so translation is not always a simple substitution. The translator must know when an established target-language equivalent is appropriate, when the term should stay in the original and when an explanation must be added.']),
   ('What we translate', [
     ('ul', ['loan, mortgage and guarantee agreements and their annexes;',
             'insurance policies, general insurance terms and conditions by type of insurance;',
             'prospectuses, key information documents (KID) and investor information;',
             'annual reports of banks and insurers, solvency and risk reports;',
             'compliance reports, internal rules, risk policies and anti-money-laundering guidelines;',
             'letters to supervisors and correspondence in complaints procedures.'])]),
   ('Terminological precision', [
     'Terms such as effective interest rate (EIR), cover, deductible, sum insured, insurance premium, recourse or bonus-malus have precisely defined equivalents. Substituting or mistranslating one can change the meaning of contract provisions. The same applies to the difference between “guarantee” and “surety”, “policyholder” and “insured person”, or “cancellation” and “withdrawal from the contract”. These differences are not stylistic but legal.',
     'That is why we prepare a glossary for each client and use it across all documents. If a bank or insurer has its own vocabulary, we follow it. If it does not, we compile one with the client based on the first translation. That way terms in policies, contracts and forms are always the same.']),
   ('Regulatory compliance', [
     'Documents for investors must meet the requirements of European supervisory authorities (ESMA, EIOPA, EBA) and domestic supervisors. Prospectuses and key information documents have a prescribed structure, mandatory risk warnings and often fixed wording that must not be changed. The translation must respect these requirements: prescribed headings stay, warnings are verbatim, figures and percentages are not rounded.',
     'The same applies to documents the customer receives when concluding a contract. Standardized forms (e.g. pre-contractual information on consumer credit) have established Slovenian designations that the translator must know and use.',
     'Our translation does not replace legal advice. Where the original contains unclear or ambiguous text, we do not “correct” it but alert the translator to ask the client. That keeps the translation faithful to the original.']),
   ('Where it most often goes wrong', [
     'The most common errors in translating financial documents are not linguistic but semantic. The first example is contractual deadlines: “within 30 days of receipt” and “within 30 days of service” are not the same. The second is amounts and currencies: “1.000,50” in Slovenian notation is “1,000.50” in English, and if the translator copies the notation by mistake, the amount changes by a factor of a thousand. The third is abbreviations: an abbreviation generally known in one language can be unknown in another, or mean something different.',
     'A fourth pitfall is differences in legal systems. Insurance terms in one legal order are designed differently than in another; the concept of “liability” is not the same everywhere. In such cases the translator adds an explanation in a note in the first translation or proposes a solution to be confirmed by the client’s lawyer. That way we avoid a translation that is grammatically correct but substantively misleading.',
     'We therefore recommend that the client marks the legally most important parts of the document (definitions, exclusions, deadlines) before translation, and that these parts are reviewed again after translation, independently of the first translator.']),
   ('Certified translation and authentication', [
     'For some procedures (e.g. submitting documents to a court, supervisory authority or foreign bank) a certified court translation by a court interpreter is required. Certification means the translator guarantees with signature and stamp that the translation corresponds to the original. Before ordering, check whether the institution actually requires it and in which language. If you are unsure, send us the document and we will advise.']),
   ('Confidentiality and speed', [
     'Financial documents contain personal and business data. We have confidentiality agreements with all translators and process files in a controlled environment. Where needed, we also sign an agreement with your institution.',
     'Deadlines in the financial industry are often short, especially around issuances, tenders or supervisory procedures. For large documents we split the work between several translators who use a shared glossary and memory, and one editor then reviews all texts so the style is uniform.'])],
  faq=[('Can you translate a loan agreement in a few days?', 'Usually yes. The deadline depends on length and complexity. Within one working day of receiving the document we send a quote with deadline and price.'),
       ('Is a certified translation required for banking documents?', 'Sometimes. The requirement depends on the institution accepting the document. If you are unsure, ask the recipient or send us the document and we will advise.'),
       ('How do you ensure terms are consistent between documents?', 'With a shared glossary and translation memory that we use for all documents of the same client.'),
       ('Do you also translate key information documents (KID)?', 'Yes. We observe the prescribed structure and mandatory warnings, which we do not change.')]),

 dict(path='/znanje/blagovna-znamka-na-tujem-trgu', tldr_h=T, faq_h=F,
  tldr=['A brand name, slogan and tone must work in the target language; a literal translation is not enough.',
        'Run the linguistic check before trademark registration and packaging print, as later changes are far more expensive.',
        'Check meaning, pronunciation, associations, domain availability and compliance with cultural habits.',
        'A style guide for brand tone lets translators keep the brand voice across all languages.'],
  body=[
   ('Why a brand name needs a linguistic check', [
     'Entering a new market is both an opportunity and a risk. A brand name that works excellently in one language can mean something entirely inappropriate in another, or simply sound funny. Well-known cases of products that had to change their name or slogan when entering a foreign market are not rare, and the reasons are usually simple: nobody asked a native speaker.',
     'A linguistic check is cheap compared with the consequences. It is done by a translator or linguist who knows the target language and culture first-hand, and takes a few days. The result is a report in which, for each proposal, the name, slogan and key messages are assessed for meaning, pronunciation and associations.']),
   ('What we check', [
     ('ul', ['whether the brand name means anything in the target language or resembles something inappropriate, including in dialects and slang;',
             'whether it is pronounceable and the spelling recognizable (e.g. special characters or letters the target alphabet lacks);',
             'whether the slogan and messages work in the target culture, not only linguistically but also in substance;',
             'whether colors, symbols and imagery are suitable (in some cultures colors or numbers carry special meanings);',
             'whether suitable domains and social media handles are available;',
             'whether the name clashes with existing trademarks (this is a legal assessment made by a patent attorney, which the linguistic check complements).']),
     'The check is not censorship. The purpose is not to find a reason not to use the name but to recognize an issue early enough for a conscious decision. Sometimes it is enough to keep the name and change the slogan or product naming in the target market.']),
   ('Name, slogan and transcreation', [
     'Names and slogans are rarely translated literally. Instead, transcreation is used: the text is created anew to evoke the same feeling in the target language. This requires cooperation between translator and marketing team: the translator proposes solutions, marketing chooses, a lawyer checks protection.',
     'When you decide on a single name worldwide, it makes sense to keep the name and complement it in each market with a short descriptor (e.g. the product category in the target language). That way the brand is recognizable and the buyer understands what you are selling.']),
   ('Brand tone and style guide', [
     'Every brand has its tone: formal, youthful, expert, playful. The translation must keep that tone, not lose it in generic language. This is best achieved with a style guide, which records: how the customer is addressed (informal or formal), sentence length, use of humor, the words the brand uses and the words it avoids.',
     'We prepare a style guide for each language together with you. It contains examples of good and bad translations, a glossary of key terms and instructions for handling headlines, buttons and ads. Translators and proofreaders use it on every project, so the tone does not change if the translator changes.']),
   ('When and how to carry out the linguistic check', [
     'Carry out the linguistic check before trademark registration and packaging print. A change after printing or registration is significantly more expensive: new packaging, a new trademark filing, corrections on the website and in all promotional materials. We recommend including the check already at the name-design stage, when there are more options.',
     'The process is usually as follows: you send a list of names, slogans and keywords for the target markets; the translator prepares an assessment with an explanation for each market; together you choose a solution, and then the style guide and translation of the remaining materials are prepared.']),
   ('What can go wrong: typical cases', [
     'The most common problem is simple: the name or slogan has a different meaning in the target language. Sometimes the meaning is funny, sometimes offensive, and sometimes simply meaningless. The second typical problem is pronunciation: a name a foreign reader cannot pronounce is hard to remember and hard to search for. The third problem is cultural inappropriateness: an image, color or metaphor that works positively in the home culture does not in a foreign one.',
     'The fourth problem is online expectations. If the buyer in the target language searches for your product category using a different term than the one your brand uses, a search engine will not find you. We therefore complement the linguistic check with keyword analysis in the target language, which shows how people search for products like yours.',
     'It is also important not to translate product and service names one by one without the whole picture. If the brand name does not change but product names do, confusion arises; if both change, recognizability is lost. That is why we make the naming decision at the level of the whole product family.']),
   ('What else belongs with it', [
     'Besides the name and slogan, you should also review what is “around” it: user manuals, packaging, website, offers and terms of business. It often happens that the name is checked but the text on the packaging contains an error. We therefore advise carrying out the review on the entire communication package, not just the name.'])],
  faq=[('Do I have to translate the brand name?', 'Usually not. Names are rarely translated, but they should be checked for what they mean in the target language and how they are pronounced. Sometimes adding a descriptor or changing the slogan is enough.'),
       ('How long does a linguistic check take?', 'For a few names and slogans, usually a few working days. For several markets at once, we extend the deadline accordingly.'),
       ('Does the linguistic check replace a check by a patent attorney?', 'No. The linguistic check assesses meaning and effect; legal protection of the name and clashes with existing trademarks are checked by a patent attorney.'),
       ('What is a style guide?', 'A document defining tone, terms and writing rules for a given language. It lets translators write in the voice of your brand.')]),
]
