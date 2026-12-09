T, F = 'At a glance', 'Frequently asked questions'
ARTICLES = [
 dict(path='/znanje/tehnicna-dokumentacija-in-ce-oznaka', tldr_h=T, faq_h=F,
  tldr=['The CE mark is the manufacturer’s declaration that a product complies with European legislation; the technical documentation proving this must be available in the language of the country where the product is sold.',
        'The documentation covers the product description and drawings, risk analysis, test reports, certificates, and instructions for use and safety instructions.',
        'Market surveillance authorities may demand a translation; incomplete or wrong documentation can mean withdrawal of the product from the market.',
        'Plan translation already in the product development phase, not only at export, to avoid delays and additional costs.'],
  body=[
   ('What the CE mark means and why language matters', [
     'The CE mark is the manufacturer’s declaration that a product meets the requirements of the European legislation that applies to it: directives and regulations on machinery, low voltage, electromagnetic compatibility, medical devices, toys, radio equipment and others. The manufacturer thereby takes responsibility for conformity and proves it with technical documentation.',
     'A product can be sold on the EU market only if appropriate instructions and safety information are attached in a language users understand. Individual countries determine the languages in which instructions must be provided. In Slovenia that is as a rule Slovenian. Technical documentation must be available on request of the authorities in a language they understand.']),
   ('What technical documentation covers', [
     ('ul', ['product description, intended use and drawings;',
             'risk analysis and safety assessment;',
             'a list of harmonized standards applied;',
             'test reports and certificates of notified bodies;',
             'the EU declaration of conformity;',
             'instructions for use, installation and maintenance and safety instructions;',
             'markings on the product and packaging.']),
     'The scope depends on the product and the applicable legislation. For medical devices or machines with higher risk the documentation is very extensive, and for simpler products shorter.']),
   ('Why translation is important', [
     'Market surveillance authorities may require translation of documentation. Incomplete or wrongly translated documentation can mean withdrawal of the product from the market, a sales ban or a fine. More important still, a wrongly translated safety warning can injure a user, which also means civil liability for the manufacturer.',
     'For instructions for use, comprehensibility is important: the user must understand without doubt how to install, use and maintain the product safely. The translation is therefore done by a translator with technical knowledge, not just linguistic.']),
   ('What must be translated', [
     'As a rule, instructions for use, safety warnings, markings on the product, the declaration of conformity and the parts of the documentation required by the authority are translated. Technical drawings and test reports are usually translated only on request, as they are often in English, which authorities accept.',
     'For the EU declaration of conformity the exact wording must be watched: references to directives, standards and the notified body must remain literally the same as in the original. Any change can mean the declaration is not valid.']),
   ('Terminology and standards', [
     'Technical terminology must be consistent with Slovenian standards (SIST) and legislation. The translator uses official translations of standards and directives and the terminology used by Slovenian authorities. For individual products we prepare a glossary that the manufacturer aligns, which is especially important when you use the same terms in instructions, on packaging and in software.',
     'We recommend a review by an expert at your company who checks technical correctness before the documentation is published.']),
   ('Process and timeline', [
     'Plan translation already in the product development phase, not only at export. If the text is final only a few days before sale, there is no time for review and corrections. We recommend that with every change to the product the instructions are updated too and that only the changes are translated, which is faster and cheaper with translation memories.',
     'For export to several countries it is useful to prepare all translations at the same time with a shared glossary and maintain a single version of the original.']),
   ('Form and layout', [
     'Instructions are often prepared in layout programs (InDesign, FrameMaker) or XML. We translate directly in the source file or via export and then take care of the layout: text length, symbols, warnings and images must be in the right place. Warning symbols and colour markings stay consistent with the standards.']),
   ('Common mistakes', [
     'The most common mistake is ordering the translation too late, when the product is already ready for sale. The second is translating instructions without technical review: a term is linguistically correct but does not exist in the profession or means something else. The third is inconsistent translation of safety warnings, where different levels (danger, warning, caution) are translated with the same term.',
     'Versions of documentation are also a problem when different texts of instructions for the same product are in circulation. We therefore recommend uniform version control and clear marking.']),
   ('Manufacturer liability', [
     'The manufacturer, importer or distributor that places a product on the market is responsible for conformity and instructions. If instructions in Slovenian are not adequate, the inspectorate can act against any of them. For imports from third countries the importer must check that the product has appropriate markings and instructions. The translator does not take responsibility for the conformity of the product but ensures that the translation is faithful to the original.']),
   ('Retention of documentation', [
     'The manufacturer must keep technical documentation for a set period after the last product has been placed on the market, usually ten years. It therefore makes sense to also keep translations and versions that applied at the time of sale. We keep files by agreement or hand them to you together with the translation memory.']),
   ('How to start', [
     'Send a list of documents, the target countries and languages, and also the type of product and the directives that apply to it. Tell us by when you must have the documentation. We prepare a quote and propose a process that includes glossary, translation, expert review and layout.'])],
  faq=[('Must technical documentation be in Slovenian?', 'Instructions for use and safety information must be in Slovenian. Other parts of the documentation may be required in Slovenian by the authority or accepted in English; the competent authority decides.'),
       ('What if the product changes?', 'Update the documentation and translate the changes. With translation memory only changed parts are translated.'),
       ('Do you also translate the declaration of conformity?', 'Yes. For the declaration we preserve the exact wording of references to directives and standards.'),
       ('Do you also do instruction layout?', 'Yes, we translate in source formats and take care of layout, symbols and warnings.')]),

 dict(path='/znanje/tehnicna-dokumentacija-it', tldr_h=T, faq_h=F,
  tldr=['Documentation for IT products is intended for developers, administrators or end users; each audience requires a different approach.',
        'Developer documentation (API, SDK) often stays in English, administrator documentation requires accurate translation, and user documentation full translation adapted to the level of knowledge.',
        'Code, commands, parameter names, file paths and system messages stay in their original form.',
        'Documentation in Markdown, DITA or a CMS is translated with preservation of markup and structure.'],
  body=[
   ('Why IT documentation needs a special approach', [
     'Technical documentation for IT products is intended for developers, administrators or end users. Each audience requires a different approach to translation: a developer wants precise terms and code examples, an administrator steps and commands, a user simple language and screenshots. The translator must understand the technology or may translate a command or the name of a button wrongly.',
     'Poor translation of documentation increases the number of calls to support, slows product adoption and reduces trust in the manufacturer. A good translation reduces support costs and improves user experience.']),
   ('Three levels of documentation', [
     ('ul', ['developer documentation (API, SDK): often stays in English, only accompanying text is translated;',
             'administrator instructions: accurate translation with commands and parameters preserved;',
             'user instructions: full translation adapted to the user’s level of knowledge.']),
     'For developer documentation it is almost universal practice that it stays in English, because developers search by English terms and examples. We translate introductions, getting-started guides and descriptions, but not API reference pages.']),
   ('What is not translated', [
     'Code, commands, parameter names, file paths and errors that the system prints stay in their original form. The translator must know what is text for the user and what is a technical element. Example: in the sentence “Run the command npm install” the command is not translated, but the explanation around it is.',
     'Where the user interface is not yet translated, the name of a button stays in English, and a translation may appear in brackets. If the interface is translated, exactly the same term is used as in it; it is therefore advisable to translate the interface and documentation together, with the same glossary.']),
   ('Tools and formats', [
     'Documentation in Markdown, DITA, reStructuredText or CMS systems is translated with preservation of markup and structure. Work takes place directly in source formats or via a translation tool that protects code and tags. That way we avoid errors in export and import.',
     'For documentation in a repository (Git) we can join your workflow: translations are submitted as pull requests or through integration with a translation system. Changes in the original automatically trigger translation of only the changed strings.']),
   ('Terminology and style', [
     'IT terminology changes quickly and Slovenian often lacks uniform usage. Together with the client we therefore decide which terms we translate (e.g. “file”, “folder”, “settings”) and which we keep (e.g. “API”, “token”, “cache”). We record decisions in a glossary and use them across all documentation.',
     'The style should be clear, in the second person or impersonal, depending on your guidelines. Instructions should be short, in the imperative and with one step per sentence.']),
   ('Updates and versions', [
     'Software develops fast, so translations must be maintained. We provide a translation memory that allows only the changes to be translated in a new version. We also recommend clear marking of documentation versions so it is clear to every user which product version is described.']),
   ('Quality', [
     'Translations are done by translators with IT experience. After translation comes a technical review and, where needed, testing: we check that the instructions match the product and that screenshots are translated where necessary. All steps follow ISO 17100.']),
   ('Common mistakes', [
     'The most common mistake is translating things that should not be translated: commands, function names or system messages. The second is inconsistency with the interface, when documentation mentions a “Save” button and the interface shows it as “Shrani”. The third is unreviewed machine translation, which distorts commands or deletes code markup.',
     'We therefore always use a translation tool that protects code and tags, and ask the client for access to the product or screenshots so that we can check the text in context.']),
   ('Localizing screenshots and videos', [
     'Instructions contain many screenshots. If the interface is translated, the images must be replaced or their labels translated. For videos we translate subtitles or dubbing, and for interactive guides the text in tooltips. We recommend preparing images with a separate text layer so they can be updated quickly.',
     'We agree all this at the start of the project, together with file formats and the way of delivery.']),
   ('User support', [
     'Besides documentation we also translate knowledge bases, support replies, error messages and product notifications. The same terminology applies to these texts as to instructions, so we include them in a shared glossary. That way the user meets the same terms in different channels and finds a solution more easily.']),
   ('Review and testing', [
     'For more demanding manuals we do a review by your expert or try the steps on the actual product. That way we discover unsuitable terms or explanations that do not match how the program works and correct them before publication. User feedback after publication is entered into memory and glossary.',
     'This makes the documentation better from version to version.']),
   ('How to start', [
     'Send a sample of the documentation and tell us the format, target languages and audience. We prepare a quote, a proposed glossary and a pilot translation of a few pages. For larger projects we set up a connection with your repository or CMS.'])],
  faq=[('Do you also translate API documentation?', 'We usually translate introductory parts and guides and leave the reference part in English, since developers search by English terms. By agreement we also translate this.'),
       ('What is not translated in technical documentation?', 'Code, commands, parameter names, file paths and system messages.'),
       ('Which formats do you work in?', 'Markdown, DITA, XML, reStructuredText, HTML, CMS systems and others. Markup and structure are preserved.'),
       ('Can you work directly in our repository?', 'Yes, by agreement we join your workflow or use integration with a translation system.')]),

 dict(path='/znanje/tehniski-prevodi-zakaj-je-doslednost-terminologije-odlocilna', tldr_h=T, faq_h=F,
  tldr=['In technical documentation the same component is called the same thing across hundreds of pages; a single inconsistency can mean wrong assembly or a warranty dispute.',
        'We ensure consistency with translation memory (TM), a termbase and independent proofreading under the four-eyes rule (ISO 17100).',
        'We often translate instructions for use, technical specifications, safety data sheets, drawings and labels, and quality procedures.',
        'Formats such as InDesign, FrameMaker, AutoCAD or XML/DITA are no obstacle: we translate directly in the source file, so the layout stays unchanged.'],
  body=[
   ('Why terminology consistency is so important', [
     'Instructions for use of a machine, service manuals and safety data sheets share one characteristic: the same component is called the same thing across hundreds of pages. If a translator translates “coupling” once as “sklopka” and another time as “spojka”, the document is unprofessional and in the worst case dangerous. A service technician does not know whether it is one part or two and may order the wrong part or replace it.',
     'Inconsistency also causes legal and financial consequences: warranty claims because of wrong assembly, complaints, extra calls to support and loss of brand reputation. Terminology in technical texts is therefore a first-order quality criterion.']),
   ('How we ensure consistency', [
     ('ul', ['translation memory (TM): once-translated sentences are reused, which ensures sameness and lowers the cost of recurring text;',
             'termbase: the client’s dictionary of terms, aligned with the company’s internal nomenclature;',
             'independent proofreading: a second expert checks under the four-eyes rule of ISO 17100;',
             'automatic terminology and number checkers in the translation tool;',
             'review after publication, where the client reports corrections that are entered into memory.'])]),
   ('Translation memory and termbase', [
     'Translation memory stores translated sentences; when the same or a similar sentence recurs, the tool offers it to the translator. The saving is greatest with manuals for similar products or with updates: only the changes are translated. Repetitions (repetitions, matches) are usually charged with a discount.',
     'A termbase is a list of terms with translations, definitions and usage notes. We prepare it together with your experts or from existing documents. The base is also our commitment: it remains your property and you can use it with other providers too.']),
   ('Which documents we translate most often', [
     'Instructions for use and maintenance, technical specifications, safety data sheets (under REACH/CLP), drawings and labels, ISO 9001 quality procedures, and logbooks and service booklets. We also translate parts catalogues, labels and messages in machine software, where the terminology is the same as in the instructions.',
     'For every document we check who will read the translation (service technician, operator, inspector) and what level of technical knowledge it presupposes.']),
   ('Formats are no obstacle', [
     'Technical documentation is often in InDesign, FrameMaker, AutoCAD or XML/DITA formats. Modern tools allow translation directly in the source file, so the layout is preserved and manual transfer of text is avoided. For drawings we translate text in labels and tables and ensure everything is legible.',
     'After translation we check the layout: whether the text is too long, whether images and notes are in the right place and whether symbols and units are correct.']),
   ('Typical mistakes without consistency', [
     'In translation without a termbase the same term is translated in several ways, different translators use different equivalents, and numbers and units are written inconsistently. Terms that are used in several ways in Slovenian are also a common problem: one must be chosen and used everywhere.',
     'The solution is that at the start of the cooperation we prepare a glossary and have it approved, and then maintain it with every new project.']),
   ('What a good glossary looks like', [
     'A good glossary contains the source term, the chosen translation, a short definition, context of use and prohibited or discouraged equivalents. For individual terms we also note whether they are used for the product, in software or in legal text. The glossary is approved by the client and becomes binding for all translators.',
     'In larger companies the glossary is linked to the nomenclature used in design, sales and service. If terms differ between departments, they must be aligned before translation begins.']),
   ('The ISO 17100 standard', [
     'ISO 17100 sets requirements for translation services: a qualified translator, review by a second expert, checking of the text and a documented process. For the client this means quality is predictable and verifiable, not dependent on an individual.',
     'For technical texts we add an expert review by the client’s specialist, who checks the content correctness of terms.']),
   ('Updates and maintenance', [
     'With each new version of a product or document only the changes are translated and the rest is taken over by translation memory. This shortens the deadline and lowers cost while keeping consistency. We recommend that memory and glossary are maintained regularly and clients’ corrections entered into them, so the same wording does not remain in circulation.']),
   ('Example from practice', [
     'In translating a service manual for an industrial machine it can happen that one translator renders the term “bearing” as “ležaj” and another as “nosilec”. A termbase prevents such divergence: the manual has the same term on all pages and service technicians do not guess which part to replace.',
     'The same applies to safety data sheets: the name of the substance, the hazard class and first-aid measures must be accurate and uniform, or consequences can be serious.']),
   ('How to start', [
     'Do you have technical documentation to translate? Send us the files and we will prepare a quote with a discount for repetitions. If you have existing translations or a dictionary, attach them so we can include them in the translation memory.'])],
  faq=[('What is translation memory?', 'A collection of already translated sentences that the tool uses for repetitions. It ensures consistency and lowers costs.'),
       ('Does the glossary remain ours?', 'Yes. The termbase and translation memory are your property and you can use them elsewhere.'),
       ('What is the four-eyes rule?', 'One expert translates and a second reviews, as required by ISO 17100.'),
       ('Do you translate directly in InDesign or FrameMaker?', 'Yes. We translate in the source file or via export and take care of layout.')]),

 dict(path='/znanje/transkreacija-oglasevalska-sporocila', tldr_h=T, faq_h=F,
  tldr=['An advertising slogan that works in one language often makes no sense in another; transcreation is creative translation that preserves the goal and effect of the message.',
        'You need it for slogans and campaign headlines, product names for foreign markets, text for social networks and ads, and humorous or culturally specific messages.',
        'The transcreator receives a creative brief and prepares several variants from which the client chooses.',
        'Translation preserves the content of the original, transcreation preserves the effect: the text may change completely.'],
  body=[
   ('Why translation is sometimes not enough', [
     'An advertising slogan that works in one language often makes no sense in another. Wordplay, rhyme, cultural allusion and humor do not carry over literally. There are known examples of product names that mean something inappropriate in a foreign language, and of slogans that were translated literally and sound funny or offensive.',
     'Transcreation is creative translation that preserves the goal and effect of the message, even if the text changes completely. A transcreator is not just a translator but also a copywriter: they write as though the message had been created in the target language.']),
   ('When you need transcreation', [
     ('ul', ['advertising slogans and campaign headlines;',
             'names of products and services for foreign markets;',
             'text for social networks and ads;',
             'humorous or culturally specific messages;',
             'videos, radio ads and audio recordings;',
             'brand presentations and company stories.']),
     'For technical text or instructions transcreation is not needed: there accuracy matters, not creativity. For messages that should address the reader emotionally the opposite is true.']),
   ('How it works', [
     'The transcreator receives a creative brief: what the message must achieve, who the target group is, what tone you want and what to avoid. It is also important that they see the context: the image, video, place of publication and any constraints. They then create several variants that the client assesses and selects from.',
     'For each variant the transcreator prepares a short explanation (back-translation) that says in plain language what the text means and why it is shaped that way. That way a client who does not speak the target language can also judge suitability.',
     'After the choice come refinement, checking with a lawyer if the message contains promises or comparisons, and a final proofread.']),
   ('The difference from translation', [
     'Translation preserves the content of the original. Transcreation preserves the effect: the text can change completely if that is needed for the same audience response. Translation is measured by fidelity, transcreation by effectiveness: does the reader feel the same thing the original wanted to convey.',
     'That is why it is also priced differently. Translation is usually charged per word, and transcreation per hour or per project, because it requires more creative work and more variants.']),
   ('Product and brand names', [
     'For product names we check several things: meaning in the target language, pronunciation, associations, availability of the name (trademark, domain) and the rules of the target market. Sometimes it is best to keep the name, sometimes adapt it or choose a new one. Checking trademark availability is done by a lawyer or intellectual-property agency.']),
   ('Measuring effect', [
     'For larger campaigns it makes sense to test the effect: A/B testing of ads, focus groups or a pilot campaign. Results are valuable for choosing a variant and for improving later messages. The transcreator works with the marketing team and adapts the text according to the results.']),
   ('Common mistakes', [
     'The most common mistake is ordering ordinary translation where transcreation is needed: the slogan is translated literally and loses effect. The second is an inadequate brief: the transcreator does not know who the message is for, what the brand tone is and what the goal of the campaign is. The third is a character limit that no variant respects.',
     'Expectations are also often a problem: the client expects the text to resemble the original and the transcreator had to change it. We therefore attach an explanation of what was changed and why.']),
   ('Cultural differences', [
     'Cultures differ in how directly they advertise, how they use humor, what comparisons are acceptable and how they handle sensitive topics. A Slovenian reader is usually skeptical of exaggerated promises, a German of unsupported claims, and an Italian more receptive to emotional appeal. The transcreator knows these differences and takes them into account when shaping the message.',
     'Attention is also required for colours, symbols, holidays and historical events that a message might mention or refer to.']),
   ('Brand tone and style guide', [
     'For regular clients we prepare a brand style guide for each language: how we address people (informal or formal), what the tone is, which terms we use and which we avoid. The guide shortens preparation time and ensures that the brand is recognizable in all campaigns and channels.',
     'The guide is extended with every project, so the brand’s style also strengthens over the long term.']),
   ('Which campaigns it pays off for', [
     'Transcreation is more expensive than ordinary translation, so it pays off where a message has large reach or impact: main campaigns, product names and slogans used for several years. For everyday texts such as product descriptions or news, creative translation with fewer variants is enough.',
     'For new markets we recommend doing transcreation for key messages and translating and adapting the rest according to the guidelines that emerge during this work.']),
   ('How to start', [
     'Send the original message, the brief, target markets and languages and the channel of publication. Add any image or video material. We prepare a proposal and a quote stating the number of variants you will receive.'])],
  faq=[('What is transcreation?', 'A creative adaptation of a message to the target market that preserves the goal and effect of the original, not necessarily its words.'),
       ('How many variants do I get?', 'Usually two to three for each message, more by agreement.'),
       ('Will I understand what the text means if I do not speak the language?', 'Yes. For each variant you get a short explanation in Slovenian of what it means and why it is shaped that way.'),
       ('Do you check the product name?', 'We check meaning, pronunciation and associations; trademark availability should be checked by an intellectual-property expert.')]),
]
