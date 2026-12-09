T, F = 'At a glance', 'Frequently asked questions'
ARTICLES = [
 dict(path='/znanje/zdravniska-dokumentacija-za-zdravljenje-v-tujini', tldr_h=T, faq_h=F,
  tldr=['More and more patients turn to foreign clinics for treatment or a second opinion; the key condition is understandable and accurately translated medical documentation.',
        'You usually need discharge letters and medical histories, reports of specialist examinations and tests (CT, MRI, histology), and operative reports and treatment plans.',
        'Medical terminology is very specific: diagnoses, doses and descriptions of tests must be translated so that a foreign doctor understands them without ambiguity.',
        'Obtain the documentation in electronic form, check whether the clinic requires a certified translation and agree priority handling for urgent cases.'],
  body=[
   ('Why translation is key for treatment abroad', [
     'More and more patients turn to foreign clinics for treatment or a second opinion. The reasons vary: a rare disease, specialist surgery, a shorter waiting time or a wish for an additional opinion. The key condition is understandable and accurately translated medical documentation. A foreign doctor cannot assess a case if they do not understand what was done, what was found and how treatment went.',
     'An error or deficiency in translation can prolong the consultation, require repeated tests or even influence the choice of treatment. Translating documentation is therefore an investment in patient safety.']),
   ('What you usually need', [
     ('ul', ['discharge letters and medical histories;',
             'reports of specialist examinations and tests (CT, MRI, ultrasound, histology, laboratory);',
             'operative reports and treatment plans;',
             'a list of medications and doses and data on allergies;',
             'vaccination records and past illnesses;',
             'rehabilitation reports and referrals;',
             'consents and authorizations for sharing data.']),
     'The clinic tells you which documents are needed. Ask whether it wants the complete documentation or a summary and in what form it accepts it.']),
   ('Why professional translation', [
     'Medical terminology is very specific: diagnoses, doses and descriptions of tests must be translated so that a foreign doctor understands them without ambiguity. Latin terms, abbreviations and classifications (ICD-10, TNM, RECIST) have established use that the translator must know. The difference between “benign” and “malignant”, “acute” and “chronic” or “stable” and “progressive” is decisive.',
     'An error can influence the decision on treatment. Translations of medical documentation are therefore done by translators with medical knowledge or experience and, where needed, reviewed by an expert. Machine translation without review is not suitable for this field.']),
   ('Abbreviations, doses and units', [
     'Medical documentation is full of abbreviations that differ between countries and institutions. The translator resolves them or leaves them in the original with an explanation. For doses and units (mg, ml, IU, mmol/l) particular precision is needed: a wrong decimal comma or unit can be dangerous. Names of medicines are translated by international nonproprietary names (INN), because brand names can differ between countries.']),
   ('Practical tips', [
     'Obtain the documentation in electronic form (PDF), preferably legible. Scanned handwritten reports are harder to read and can prolong the translation. Check whether the clinic requires a certified translation or a professional translation is enough. For urgent cases agree priority handling.',
     'Before translating, think about what you really need: a summary by the treating doctor, which we translate, is often enough, and then we add key reports as needed. That saves time and cost, and the clinic gets the essential information faster.']),
   ('Confidentiality of health data', [
     'Health data is a special category of personal data. We process it in line with the GDPR and a confidentiality agreement, access is limited to translators on the project, we do not upload files to public online tools and we delete them after completion. Translators are bound to secrecy.']),
   ('Deadlines and urgent cases', [
     'For urgent cases (urgent referrals, waiting for surgery) we can do the translation in a few hours to one day, depending on volume. Send the documentation and tell us the deadline, and we confirm feasibility and price. If there is a lot of documentation we divide the work among several translators with a uniform glossary.']),
   ('Common mistakes', [
     'The most common mistake is sending illegible scans or photos of documents that the translator cannot read reliably. The second is translation without a summary: the clinic receives a hundred pages of reports and does not know what is essential. The third is incomplete documentation: a chronology of treatment, a list of medications or a key report is missing.',
     'Consistency is needed in names and dates: the patient’s name, date of birth and insurance number must be written the same in all documents, or the clinic doubts identity.']),
   ('Health insurance and costs', [
     'If treatment abroad is financed by an insurer or institute, approval often requires translations of documentation in a particular language and form. Before ordering a translation, check with the payer which documents and in what form it requires, and whether the translation must be certified. That way you avoid translating twice.',
     'Translations of bills and post-treatment reports may also matter for reimbursement of costs. After returning we can also translate foreign reports that the treating doctor at home needs.']),
   ('Returning home and follow-up care', [
     'After treatment abroad you need a translation of reports into Slovenian for your personal doctor, specialist or insurer. We translate discharge letters, operative reports, rehabilitation instructions and prescriptions. It is important that names of medicines, doses and dosing instructions stay clear, as the course of treatment at home depends on them.']),
   ('How to start', [
     'Send scanned documents and tell us the target language, the name of the clinic and the deadline. If the clinic requires a certified translation, state it. We prepare a quote and, where needed, advice on which documents to translate first.'])],
  faq=[('Does the clinic require a certified translation?', 'It depends on the clinic. Check with it; if a certified translation is not required, a professional translation is enough, which is usually cheaper.'),
       ('How quickly can you translate the documentation?', 'In urgent cases in a few hours to one day, depending on volume.'),
       ('Do you also translate imaging (CT, MRI)?', 'Images are not translated; we translate the reports and descriptions that accompany them. The clinic usually receives the scans in digital form.'),
       ('Is the translation confidential?', 'Yes. We process data in line with the GDPR and delete it after completion.')]),

 dict(path='/znanje/kako-preveriti-kakovost-strojnega-prevoda', tldr_h=T, faq_h=F,
  tldr=['Machine translation often sounds natural even when it contains errors; do not judge it by how smoothly it reads.',
        'Five quick checks: meaning, numbers and names, terminology, omissions and additions, and tone and style.',
        'Test it on a sample you know well; if you find errors that change the meaning, do not publish the text without review.',
        'You need an expert for legal, medical and safety content, for publication, and when you cannot judge the target language yourself.'],
  body=[
   ('Why smooth text is a trap', [
     'Machine translation often sounds natural even when it contains errors. Neural systems produce fluent sentences that are grammatically correct and convincing but sometimes wrong in content: they omit a negation, swap a number, invent a term or change the meaning. So do not judge the text by how smoothly it reads.',
     'The difference between a wrong but smooth sentence and a correct but clumsy one is often hard to see, especially if you do not speak the target language well. That is exactly why you need systematic checks.']),
   ('Five quick checks', [
     ('ul', ['meaning: compare important sentences with the original, especially negations, conditions and obligations;',
             'numbers and names: amounts, units, dates, names of people and organizations;',
             'terminology: whether the same concept is translated the same everywhere and matches the terms of your field;',
             'omissions and additions: the machine may omit or add part of a sentence;',
             'tone and style: whether it suits the reader and the brand.'])]),
   ('How to check meaning', [
     'Choose sentences that carry responsibility or obligation: “must”, “may”, “must not”, “unless”. Compare them with the original and check that the meaning is the same. With negations and conditional sentences machines often err. If a sentence is long, split it into parts and check each part.',
     'A useful trick is back-translation: you translate the text back into the original language with another tool and compare. Differences show places to look at. Back-translation is not proof of correctness, but it is a good warning.']),
   ('Numbers, names, dates', [
     'Errors in numbers are rare but expensive. Check every amount, unit, percentage and date. Watch decimal separators (comma or point), date notation (day/month or month/day) and currencies. Names of people, companies and places are sometimes translated or distorted by the machine even though they should stay unchanged.']),
   ('Terminology and consistency', [
     'In professional texts the machine translates the same term in several ways. Review whether the key term is translated the same throughout the text and compare it with the terminology collection of your field or the company glossary. If you do not have a glossary, prepare one from existing documents and use it as a benchmark.',
     'Warning: terms that are similar in English and have a different meaning in Slovenian (e.g. “actual” and “aktualen”, “eventually” and “eventualno”) are a common trap.']),
   ('Testing on a sample', [
     'Choose a passage you know well and review it using the list above. If you find errors that change the meaning, do not publish the text without review. The sample should be representative: include technical parts, numbers and longer sentences. If there are many errors, it is usually faster and cheaper for an expert to translate the text than for you to correct it.']),
   ('When you need an expert', [
     'When the text contains legal, medical or safety content, when it will be published or when you cannot judge the target language yourself. With us a second linguist compares the translation with the original, as required by ISO 17100. You can also check quality with a <a href="/en/quality/">trial translation</a>.',
     'Machine-assisted translation with revision can be a good solution for certain texts: we describe it in the article on MTPE.']),
   ('Common mistakes in using machine translation', [
     'The most common mistake is publishing machine-translated text without review. The second is entering confidential texts into public online tools, which may store the text. The third is the expectation that the machine understands context: the tool translates sentence by sentence and does not know who the text is for, which profession uses it and what the brand tone is.',
     'Short texts without context, such as titles, buttons and ads, where a word can have several meanings, are a particular problem. There the machine often chooses the wrong one.']),
   ('What the machine does well and badly', [
     'The machine is good at general, clear texts with repetitive vocabulary: summaries, instructions, email. It is weaker with texts with cultural allusions, jokes, ambiguities, legal and medical terms, and with Slovenian, where word forms are varied and grammatical errors are more frequent. For rarer language pairs quality is usually lower.',
     'It is therefore important to know the type of text: what is not critical you can check yourself, and what is critical should be reviewed by an expert.']),
   ('A sample checklist', [
     'Before publication check: whether all numbers are the same as in the original, whether names are written correctly, whether key terms match the glossary, whether the tone is suitable, whether the text has omissions, whether legal or safety sentences are accurate and whether formatting (headings, lists) remains unchanged. If you cannot be sure about any point, ask an expert to review.']),
   ('How to start', [
     'Send the text, the purpose of use and the target language. We tell you whether a light review is enough, whether full editing or complete translation is needed, and prepare a quote.'])],
  faq=[('How quickly can I tell whether a machine translation is good?', 'With five checks on a sample: meaning, numbers and names, terminology, omissions and additions, and style.'),
       ('Is back-translation reliable?', 'Not entirely. It shows places to look at but does not prove correctness.'),
       ('When must an expert review the text?', 'For legal, medical and safety content, for publication, and when you cannot judge the target language yourself.'),
       ('Do you review machine translation?', 'Yes. We can do editing or full editing and comparison with the original.')]),
]
