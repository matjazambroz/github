T, F = 'At a glance', 'Frequently asked questions'
ARTICLES = [
 dict(path='/znanje/cat-orodja-in-prevajalski-spomin', tldr_h=T, faq_h=F,
  tldr=['CAT tools are not machine translation: a human translates, while the tool remembers translated sentences and offers them when they repeat.',
        'Translation memory lowers the price for repetitions and updates, shortens deadlines and ensures uniform terminology.',
        'The memory is built from your documents, belongs to you and can be taken with you if you change provider.',
        'It brings the most benefit for technical documentation, manuals, catalogs and content that is updated regularly.'],
  body=[
   ('What CAT tools are and are not', [
     'CAT tools (computer-assisted translation) have been standard in professional translation for more than two decades. They are often confused with machine translation, but they are something entirely different. In machine translation, the computer translates the text. With a CAT tool, a human translates and the tool helps: it splits the text into segments, stores translated segments, offers earlier solutions, checks terminology and preserves file formatting.',
     'Translation with a CAT tool is therefore just as “manual” as it used to be. The difference is that the translator has at hand a memory of everything already translated for you, and that this knowledge stays in the company even if the translator changes.']),
   ('How translation memory works', [
     'Every translated sentence (or paragraph, heading, table entry) is stored in the translation memory together with the source. When the same or a similar sentence appears again, in the same or a later document, the tool offers the translator the earlier solution. The translator confirms or adjusts it.',
     'The tool distinguishes several types of match. In a full (100%) match the sentence is identical to a previous one. In a partial (“fuzzy”) match it is similar, for example differing in one number or word. Where there is no match, the translator translates the sentence anew. At the end every new or corrected sentence is saved, so the memory is richer on the next project.',
     'Besides translation memory we use a term base (glossary) that holds approved terms. The tool warns if the translator uses a term other than the agreed one. Together with the reviewer’s quality checks (e.g. identical numbers, identical punctuation, untouched tags) this forms the basis of a quality process.']),
   ('What this means for the client', [
     ('ul', ['a lower price for repetitions and updates of documents, as repetitions are not charged in full;',
             'shorter deadlines on large projects because the translator does not translate what is already translated;',
             'uniform terminology across all documentation, even if several translators work on the project;',
             'preserved formatting of the original file (Word, InDesign, XML, HTML, software files);',
             'traceability: every translation can be compared with the source segment by segment;',
             'control of updates: when one sentence changes in English, only that sentence is translated.']),
     'The saving is greatest for documents that repeat: manuals for similar products, catalogs, data sheets, contracts and general terms. For one-off, original texts (e.g. a speech or literary text) the benefit is smaller, but consistent terminology still remains.']),
   ('Your memory is yours', [
     'The translation memory is built from your documents and is tied to your company. Over the years it becomes ever more valuable: every new project is faster and cheaper and the terminology ever more aligned. The memory is your property. On request we hand it over in a standard format (TMX for memory, TBX or Excel for glossary) so you can use it with another provider or in your own system.',
     'We ensure memory confidentiality with separate memories per client. One client’s memory is not used for another unless you expressly agreed so. Only the translators and editor working on your project have access.']),
   ('Example: how memory works with technical documentation', [
     'A company issues user manuals for a family of related machines. The documents are more than 60 percent similar: identical safety warnings, similar maintenance procedures, identical tables of technical data. The first document is translated in full. In the second, the tool automatically recognizes identical and similar segments and the translator concentrates on new ones. In the third, the share of new text is even smaller.',
     'The result is shorter deadlines and lower costs, while safety warnings do not change from document to document, which matters to supervisors and users. When the manufacturer updates a product, only the difference is translated. This is also why memory is almost essential for technical documentation.',
     'For marketing texts the benefit is smaller, but memory helps there with recurring elements: calls to action, legal notices, email footers and company descriptions. There too the style stays aligned, which the reader does not notice, though they would if it were inconsistent.']),
   ('When a CAT tool is not enough', [
     'A CAT tool is not a magic wand. If the source is poor, the translation will be poor too; repetitions of poor sentences repeat. It therefore sometimes makes sense to clean up the source before translation: unify terms, remove superfluous text and fix errors. This lowers the final cost, as fewer sentences are translated.',
     'Memory also cannot judge context. A sentence that was a correct translation in one document may be unsuitable in another. The translator therefore does not accept every suggested translation blindly but checks it. With a 100% match in a different context, attention is especially important.',
     'It is also important to distinguish memory from machine translation. Modern tools allow a machine suggestion to be included in the same interface, but that is an additional option used by agreement and with human review. We always agree this with you in advance.']),
   ('How to start', [
     'If you already have translated documents (source and translation), we can use them to build the memory: the tool aligns the sentences and the translator reviews them. That way the memory is available from the first new project. If you have no documents, we build it from scratch. Send a sample of documents and within one working day you will receive a quote with an estimate of the savings from repetitions.'])],
  faq=[('Is translation memory the same as machine translation?', 'No. In translation memory a human translates, and the tool stores translated sentences and offers them on repetition. Machine translation is a separate process that we use only by agreement.'),
       ('Who owns the translation memory?', 'You do. The memory is built from your documents, and on request we hand it over in a standard format (TMX).'),
       ('Is translation with memory cheaper?', 'For repetitions and similar sentences, yes, as these are not charged at the full rate. The saving depends on the amount of repetition in the document.'),
       ('Which formats can you work in?', 'Word, Excel, PowerPoint, InDesign, XML, HTML, JSON, software files and PDF (after conversion). We preserve the formatting of the original.')]),

 dict(path='/znanje/chatgpt-ali-prevajalec-kako-izbrati-raven-prevoda', tldr_h=T, faq_h=F,
  tldr=['The real question is not whether a machine is better than a human but how much review your text needs given the risk.',
        'Internal texts are fine with machine translation and light post-editing; published content with full post-editing; legal and safety texts with human translation and review.',
        'A machine does not take responsibility, does not align terminology between documents and does not check numbers, so human review is key.',
        'Entering text into public web tools means losing control of the data; for confidential texts choose a secure solution.'],
  body=[
   ('Machines translate well today, but not always correctly', [
     'Tools such as ChatGPT and specialized machine translation engines now translate most texts quickly and often well. A fluent, grammatically correct sentence can at the same time be wrong in substance, and that is precisely the problem: the errors are not obvious. A reader who does not know the source gets no warning that something in the translation is wrong.',
     'So the question is not whether a machine is better than a human. The question is how much review your text needs, given what happens if there is an error in it. A text that one colleague will read and a text that will be published on a website or attached to a tender carry very different risk.']),
   ('Three questions before deciding', [
     ('ul', ['Who is the text for: internal readers or the public, a customer or a supervisory authority?',
             'What happens if there is an error in the text: an inconvenience, financial damage or a legal consequence?',
             'Must the style be aligned with the brand and the company’s terminology?']),
     'If the answers are “internal readers”, “inconvenience” and “no”, machine translation is often entirely sufficient. If at least one answer differs, it must be complemented by human work. With every “yes” to the second or third question, the need for human judgment grows.']),
   ('What this means in practice', [
     ('ul', ['Internal documents read for understanding (e.g. email, internal reports): machine translation with light post-editing is enough.',
             'Published content such as websites, manuals and ads: machine translation with full post-editing and, for the brand, also a style-guide proofread.',
             'Legal documents, slogans, safety instructions, health instructions and tender documentation: human translation with review.',
             'Documents required by courts or authorities: a certified translation by a court interpreter.']),
     'The boundaries between levels are not hard. A document may start as internal and then the client sends it to a customer. It is therefore good to say at the time of ordering what the translation will be used for, not just what is in it.']),
   ('What a machine does not guarantee on its own', [
     'A machine does not take responsibility for the outcome. If a translation causes damage, there is no one who must remedy it. A machine does not align terms across all your documents: the same concept can be translated differently in different documents. It does not check numbers and formatting, which is a common problem with tables, units and dates. And it does not understand the purpose of the text: it does not know whether a sentence is a promise, a warning or a contractual provision.',
     'A text can be fluent and still wrong in substance. Typical examples are omitted sentences, swapped meanings of polysemous words, invented terms and wrongly preserved legal concepts. Modern models also show so-called “hallucinations”: added or altered details that are not in the source.',
     'If you enter texts into a public web tool, you also lose control of the data. Confidential texts, personal data and trade secrets do not belong in services that do not protect data by agreement. For such cases we use an environment with controlled access or omit machine translation.']),
   ('Three levels of service', [
     'On our website we describe three levels: machine translation with light post-editing, machine translation with full post-editing and human translation with review. The difference is how much work is done by a human and who is responsible for the result. Details are on the <a href="/en/services/machine-translation/#levels">Machine translation</a> page.',
     'Because choosing the level is a risk decision, it makes sense to make it consciously. If you are not sure which level suits your text, we assess it before starting. Send a sample of the text and the intended use, and we propose a level and deadline.']),
   ('How to decide: a simple procedure', [
     'First define the purpose: who the text is for and where it will be published. Then assess the consequences of an error: what is the worst that can happen. If the answer is “nothing serious”, choose the machine level. If the answer is “damage or a legal problem”, choose the human level. In between there is a wide area where full post-editing is appropriate. Finally, check data confidentiality and style requirements.',
     'The decision can also be split: part of the text (e.g. the summary) is translated by a human, and the rest by machine with post-editing. This approach is common in large projects where the volume exceeds the budget for full human handling.']),
   ('Common misconceptions about machine translation', [
     'The first misconception is that a longer text is translated better because the tool has more context. In reality, with long texts the tool more often omits a sentence or changes the meaning of a paragraph, so review is even more important. The second misconception is that machine translation is “just a draft” that anyone can fix. Correcting is demanding work, because the corrector must understand the source, the target language and the subject, and the errors are subtle.',
     'The third misconception is that human translation is always slow and expensive. For urgent texts we can split it between several translators, and for repetitive content, translation memory markedly lowers price and deadline. The price difference between levels is therefore often not as large as it seems.'])],
  faq=[('Is ChatGPT enough to translate a business text?', 'For internal use often yes, for publication or legal use no. It depends on what happens in case of error and who will read the text.'),
       ('Why is ChatGPT translation not enough for legal documents?', 'Because the tool takes no responsibility, may change or omit details and does not follow the legal terminology of the target system. For legal texts we recommend human translation with review or a certified translation.'),
       ('Is it safe to enter confidential texts into online tools?', 'With public tools the data leaves your environment. For confidential texts choose a service with contractual data-protection guarantees or human translation.'),
       ('How do I choose the translation level?', 'Answer three questions: who the text is for, what happens in case of error and whether the style must be aligned with the brand. If you are unsure, we will suggest the level.')]),

 dict(path='/znanje/davcna-dokumentacija-prevod', tldr_h=T, faq_h=F,
  tldr=['Transfer pricing documentation (Master file, Local file), country-by-country reports (CbCR) and tax returns often have to be available in the country’s language.',
        'Tax authorities check the text word by word; inconsistency between language versions can trigger additional questions.',
        'Official Slovenian tax terminology, OECD guidelines and consistent terminology between annual documentation sets matter.',
        'Translations are confidential and the deadline is often set by law, so plan time in advance.'],
  body=[
   ('Why international groups need translation of tax documentation', [
     'International groups must submit transfer pricing documentation and tax reports to tax authorities, often in the language of each country. When a group operates in several countries, documents accumulate: each company prepares its local documentation and the parent company the group one. Many countries require the documentation to be in the official language or accompanied by a translation.',
     'The documentation is demanding both in substance, as it describes operations, functional analysis, choice of methods and comparable companies, and legally, as it can become evidence in a tax audit. Translation is therefore not a “technical task”. An error or ambiguity in translation can change the meaning of a business description, which is the basis for assessing the price between related parties.']),
   ('What we translate', [
     ('ul', ['transfer pricing documentation: Master file (group-wide documentation) and Local file (company-level documentation);',
             'country-by-country reports (CbCR) and related notification documents;',
             'functional analyses, business model descriptions and comparability analyses;',
             'tax returns, calculations and explanatory notes;',
             'letters to tax authorities, responses in audits and applications for advance pricing agreements;',
             'intercompany transfer pricing agreements and contracts between related companies.'])]),
   ('Why precision is key', [
     'Tax authorities check documentation word by word. Ambiguity or inconsistency between language versions can trigger additional questions, a request for explanation or even an adjustment of the tax base. If the source says a company “assumes limited risk”, a translation saying “bears no risk” changes the assessment.',
     'We therefore translate faithfully, without generalizing. Where the source is ambiguous, we do not interpret it our own way but alert the translator to raise the question with the client. Decisions on content are made by the client’s tax adviser or lawyer, not the translator.',
     'We pay particular attention to numbers, formulas and cross-references. The translation must preserve the meaning of every number, unit, currency and percentage, and references to chapters and annexes must remain valid. For tables we preserve the layout so the tax authority can compare the versions.']),
   ('Terminology and OECD guidelines', [
     'We use official Slovenian tax terms and the terminology of the OECD transfer pricing guidelines. Terms such as comparable uncontrolled price, transactional net margin method, intercompany transaction or functional analysis have established Slovenian equivalents that the tax authority expects.',
     'A term base ensures that terms do not change between annual documentation sets. This matters because the tax authority often compares documentation over several years. If a term changes from year to year, it creates the impression that the meaning has changed too.',
     'Where a state regulation uses a specific term, we use it verbatim. If the source contains a term from foreign law with no suitable Slovenian counterpart, we keep it and explain it on first mention.']),
   ('Typical problems in translating tax documentation', [
     'The most common problem is inconsistency: several companies in a group prepare local documentation with their own translators, and the result is several different terms for the same concept. A tax authority comparing documentation across companies notices this. The solution is a shared glossary for the whole group that all translators use.',
     'The second problem is copying text from previous years without checking. When the business changes, the documentation must reflect it. If the translation merely carries over old wording, a mismatch arises between the documentation and the actual situation. Before translation, the client therefore marks the parts that changed, and we translate only those.',
     'The third problem is wording that is deliberately cautious in the source. Phrases such as “in the ordinary course of business”, “reasonable estimate” or “to the best of our ability” are common. The translation must keep the degree of caution and must not strengthen or soften the statement.',
     'The fourth problem is deadlines. Tax audits often bring short response deadlines. If you have a glossary and memory ready, a response translation can be produced within a few days, even for extensive documents.']),
   ('Deadlines and confidentiality', [
     'Deadlines for submitting documentation are usually set by law, so it is advisable to plan translation time in advance. If several documents are expected at once (e.g. at financial year-end), it makes sense to reserve capacity ahead and brief translators on the glossary.',
     'Tax documentation contains confidential data about prices, margins and business strategy. We have confidentiality agreements with all translators and process files in a controlled environment. Only people working on the project have access.']),
   ('Country specifics', [
     'Language requirements for documentation differ between countries: some accept documentation in English, others require translation into the official language, and others allow translation of key parts only. Before preparing a translation it is therefore useful to check the requirements of each country or confirm them with an adviser. We translate into all major European languages and many others.']),
   ('How to approach the project', [
     'Send the source, deadline, target language and, if you have them, a glossary or earlier translations. For extensive packages we can split documents among several translators, but we align them with the same glossary and one editor reviews them. If the documentation is required for a court or administrative procedure, check beforehand whether a certified translation is needed.'])],
  faq=[('Is a certified translation required for transfer pricing documentation?', 'It depends on the country and the tax authority’s requirement. An ordinary translation is often enough, but in some cases the authority requires a certified one. Check with the authority or send us the requirement.'),
       ('Do you also translate the Master file and Local file?', 'Yes. We translate both documents, including annexes, tables and cross-references, following OECD terminology.'),
       ('How do you ensure consistency between annual documentation sets?', 'With a term base and translation memory that we maintain for each client. With new documentation, approved terms and translated sentences are reused.'),
       ('Who is responsible for the content of the translation?', 'We are responsible for the fidelity of the translation, while responsibility for the content of the tax documentation remains with the client or its tax adviser.')]),

 dict(path='/znanje/dtp-obdelava-prevodov', tldr_h=T, faq_h=F,
  tldr=['DTP (desktop publishing) ensures the translated document looks as professional as the original: layout, typography and images.',
        'Text grows or shrinks in translation (German is longer than English), so without processing, tables and page breaks fall apart.',
        'We work in InDesign, Illustrator, FrameMaker, Word and PDF; with source files the result is better and cheaper.',
        'For print, a pre-press check is also needed (PDF, colors, fonts, bleed).'],
  body=[
   ('Why translation in Word is not the same as translation for print', [
     'Translating in a Word file is one thing; translating a laid-out catalog that goes to print is another. Catalogs, manuals, brochures, annual reports and packaging have demanding layouts: multiple columns, images with captions, tables, headers and footers, frames that follow the text. If the translated text is simply pasted into the original, the layout falls apart.',
     'DTP (desktop publishing) is the last step of the translation process. It ensures the translated document looks as professional as the original and is ready for print or publication.']),
   ('Why it is needed', [
     'Text grows or shrinks in translation. German is usually longer than English, French and Spanish too, and Slovenian has longer words and often longer sentences. Text that fit nicely into a button, heading or table cell in English overflows in translation or breaks at inappropriate places.',
     'Without graphic processing, text overflows frames, tables fall apart, headings end up at the bottom of pages and hyphenation is inappropriate. Languages with a different script or reading direction (Arabic, Hebrew) are especially difficult, as the whole page must be reshaped.',
     'DTP is therefore sometimes a necessary part of translation, not an add-on. When deciding on a budget, it is wise to include the cost of processing from the start, not only after translation.']),
   ('What DTP covers', [
     ('ul', ['adjusting layout and breaks of pages, paragraphs and tables;',
             'processing images with text: charts, diagrams, schemes, screenshots;',
             'adjusting typography: choosing a font that supports all characters of the target language and correct hyphenation;',
             'updating tables of contents, cross-references, headers and footers and numbering;',
             'adapting colors, units, date and number formats, if agreed;',
             'pre-press checks (preflight): image resolution, embedded fonts, color profiles, bleed and crop marks;',
             'preparing final files: print PDF, web PDF, source files.'])]),
   ('Formats and source files', [
     'We work with InDesign, Illustrator, FrameMaker, QuarkXPress, Corel, Word, PowerPoint and PDF. It is best if you provide source files, including fonts and linked images: the result is of higher quality because the layout is preserved, and cheaper because the layout does not have to be reconstructed.',
     'If you have only a PDF, it is possible, but the process is more demanding: text has to be extracted and the layout recreated. For images that contain text, we need open layers or the image source file, otherwise the text in the image has to be redrawn.',
     'For web content and software we do this differently: we translate text directly in source formats (HTML, XML, JSON, XLIFF), where classic DTP is not needed, but a visual check after translation is.']),
   ('Translation and DTP: in what order', [
     'The recommended workflow is as follows. First translation and proofreading in a translation tool that preserves tags and structure. Then preparation in DTP: inserting the translated text into the document, adjusting the layout, processing images. Then a language check of the laid-out document (proofreading), because errors often hide in the layout: missing spaces, orphans and widows, shifted cross-references. Finally the pre-press check and file delivery.',
     'Proofreading the laid-out document is the most commonly skipped step, yet the cheapest way to avoid errors in printed products. A printed error is permanent and the cost of a reprint is incomparably higher than the hours of proofreading.']),
   ('Examples from practice: where DTP helps most', [
     'In product catalogs, names, descriptions and technical specifications change in translation, while the number of pages usually stays. If the translation gets longer, the font must be reduced or frames changed; a DTP specialist does this so the look stays uniform. In manuals that contain labeled diagrams, labels in the images must be replaced, which requires access to the image source files.',
     'In brochures and flyers the aesthetics of headings matter: a long Slovenian heading must not end up at the edge of a page or in an inappropriate line. In annual reports, special care is needed with tables of figures and their captions, which must not be separated from the content.',
     'Packaging is a special category: the text must fit the space already defined by the die-cut plan, and the translation includes mandatory markings required by legislation. DTP and language review interweave here, so we recommend that the same team does both, which avoids repeated coordination.']),
   ('Why DTP also makes sense for documents that are not for print', [
     'DTP is not only for print. Documents that customers read on screen (PDF catalogs, quotes, reports, presentations) must also look tidy. A messy layout in translation gives an impression of unprofessionalism, especially for documents sent to partners, supervisors or public buyers. A little extra processing at the end of the translation process therefore often makes the difference between a document that can be sent immediately and one that still needs fixing.']),
   ('How to reduce costs', [
     'Already in the original, leave room for text expansion (typically 20 to 30 percent), do not use text as an image, choose fonts with good character support and design the document structure on styles, not manual formatting. That way adapting for a new language is quick, which means a lower cost with every subsequent language.'])],
  faq=[('What is DTP?', 'DTP, or desktop publishing, is the preparation of a document for print or publication: layout, typography, images and file checks. In translation it ensures the translated document looks as professional as the original.'),
       ('Which files do you need?', 'Ideally source files (InDesign, Illustrator, FrameMaker, Word) together with fonts and linked images. If you only have a PDF, processing is possible but more demanding.'),
       ('Does DTP include proofreading?', 'We recommend it as a separate step after layout, because errors often appear only in the laid-out document. We offer it as part of the package.'),
       ('Do you also process scripts with a different reading direction?', 'Yes. We also process right-to-left scripts (Arabic, Hebrew) and Asian scripts, where layout adaptation is required.')]),
]
