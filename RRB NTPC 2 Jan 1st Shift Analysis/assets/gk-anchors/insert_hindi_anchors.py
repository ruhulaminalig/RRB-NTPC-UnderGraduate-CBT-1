#!/usr/bin/env python3
"""Batch 3 (learner request, GK only): bilingual anchors for
../../07-GK-MCQs-SOLUTIONS.md.

For every visual-anchor caption (91 caption lines across 86 questions):
  1. key Hindi terms in the English caption get a Devanagari gloss in
     brackets on first mention — pronunciation aid, and the exact word
     form the learner will meet in the Hindi-medium paper;
  2. a full Hindi (Devanagari) version of the caption is inserted as its
     own paragraph immediately below the English caption (no label —
     same bare style as batch 2).

Nothing else changes: stems, options, answers, one-line solutions and
image embeds are untouched. Run once; refuses to run twice.
DATA is keyed "<QID>#<caption-index-within-question>".
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "..", "..", "07-GK-MCQs-SOLUTIONS.md")

# key -> (gloss replacements [(find, replace)], hindi caption)
DATA = {
"G1#0": ([("Bihar", "Bihar (बिहार)"), ("Tamil Nadu", "Tamil Nadu (तमिलनाडु)"), ("Telangana", "Telangana (तेलंगाना)")],
 "दक्कन के केंद्र को याद रखो: बिहार ने 2025 में और तमिलनाडु ने 2024 में मेज़बानी की — आठवें संस्करण की मेज़बानी तेलंगाना ने की (मानचित्र पर केसरिया चिह्न)।"),
"G2#0": ([("Japan", "Japan (जापान)"), ("Aichi–Nagoya", "Aichi–Nagoya (आइची–नागोया)"), ("Asian Games", "Asian Games (एशियन गेम्स)")],
 "पूर्वी एशिया का द्वीप-देश जापान — आइची–नागोया ने 2026 एशियन गेम्स की मेज़बानी की, जहाँ भारत ने 85 पदक जीते।"),
"G3#0": ([("Rybakina", "Rybakina (रीबाकिना)"), ("Sabalenka", "Sabalenka (साबालेंका)"), ("Australian Open", "Australian Open (ऑस्ट्रेलियन ओपन)")],
 "रीबाकिना, ऊँची उठी ट्रॉफी — उन्होंने ऑस्ट्रेलियन ओपन 2026 के फ़ाइनल में साबालेंका को हराया।"),
"G6#0": ([("hydrogen train", "hydrogen train (हाइड्रोजन ट्रेन)"), ("Haryana", "Haryana (हरियाणा)"), ("Jind", "Jind (जिंद)"), ("Sonipat", "Sonipat (सोनीपत)"), ("Delhi", "Delhi (दिल्ली)")],
 "पहली हाइड्रोजन ट्रेन हरियाणा में चलती है — जिंद से सोनीपत तक, दिल्ली के ठीक उत्तर में।"),
"G7#0": ([("Delhi", "Delhi (दिल्ली)"), ("AI Impact Summit", "AI Impact Summit (AI इम्पैक्ट समिट)"), ("Bharat Mandapam", "Bharat Mandapam (भारत मंडपम)")],
 "'नई' दिल्ली, नए दौर का विषय: AI इम्पैक्ट समिट राजधानी के भारत मंडपम में हुई।"),
"G10#0": ([("chess", "chess (शतरंज)"), ("Grandmaster", "Grandmaster (ग्रैंडमास्टर)")],
 "चश्मा, बोर्ड और सौ — भारत का 100वाँ शतरंज ग्रैंडमास्टर (कई रिपोर्टों में उनका नाम 'श्रीवत्री' लिखा मिलता है)।"),
"G11#0": ([("Singapore", "Singapore (सिंगापुर)"), ("Gukesh", "Gukesh (गुकेश)"), ("Ding Liren", "Ding Liren (डिंग लिरेन)")],
 "सिंगापुर — वह छोटा द्वीप-नगर-राज्य जहाँ गुकेश ने 2024 में डिंग लिरेन को हराया (नीचे, जीत के पल चेहरे पर हाथों के साथ)।"),
"G13#0": ([("Poshan", "Poshan (पोषण)"), ("Mid-Day Meal", "Mid-Day Meal (मिड-डे मील)")],
 "PM पोषण क्रियान्वित — स्कूली बच्चे मध्याह्न भोजन लेते हुए। पुराना नाम 'मिड-डे मील' अब PM पोषण है।"),
"G14#0": ([("Chandrayaan-3", "Chandrayaan-3 (चंद्रयान-3)")],
 "23 अगस्त — चंद्रयान-3 23 तारीख़ को उतरा: तारीख़ के लिए 'दो-तीन' याद रखो।"),
"G15#0": ([("Project Varsha", "Project Varsha (प्रोजेक्ट वर्षा)"), ("INS Varsha", "INS Varsha (INS वर्षा)"), ("Rambilli", "Rambilli (रामबिल्ली)"), ("Visakhapatnam", "Visakhapatnam (विशाखापत्तनम)"), ("Andhra Pradesh", "Andhra Pradesh (आंध्र प्रदेश)")],
 "नाम को तट पर पिन करो: प्रोजेक्ट वर्षा का परमाणु-पनडुब्बी अड्डा (INS वर्षा) आंध्र प्रदेश के विशाखापत्तनम के दक्षिण में रामबिल्ली पर स्थित है।"),
"G16#0": ([("Raj Kumar Goyal", "Raj Kumar Goyal (राज कुमार गोयल)"), ("RTI", "RTI (सूचना का अधिकार)"), ("Heeralal Samariya", "Heeralal Samariya (हीरालाल सामरिया)")],
 "राज कुमार गोयल — दिसंबर 2025 से RTI आयोग के प्रमुख, हीरालाल सामरिया के उत्तराधिकारी।"),
"G17#0": ([("Sanjay Malhotra", "Sanjay Malhotra (संजय मल्होत्रा)"), ("RBI", "RBI (भारतीय रिज़र्व बैंक)")],
 "दास → मल्होत्रा: संजय मल्होत्रा दिसंबर 2024 में RBI की सबसे बड़ी कुर्सी पर बैठे।"),
"G18#0": ([("Cochin Shipyard", "Cochin Shipyard (कोच्चिन शिपयार्ड)"), ("Kochi", "Kochi (कोच्चि)")],
 "भारत का पहला स्वदेश-निर्मित विमानवाहक पोत कोच्चिन शिपयार्ड, कोच्चि से निकला — 'कोच्चिन वाहक बनाता है'।"),
"G19#0": ([("ICGS Samarth", "ICGS Samarth (ICGS समर्थ)"), ("Coast Guard", "Coast Guard (तटरक्षक बल)")],
 "समुद्र में ICGS समर्थ — समर्थ/सार्थक श्रेणी के जहाज़ नौसेना के नहीं, तटरक्षक बल के अपतटीय गश्ती जहाज़ हैं।"),
"G21#0": ([("Amendment", "Amendment (संशोधन)")],
 "61वाँ संशोधन — इसे '6-1' पढ़ो: मतदान की आयु एक ही छलाँग में 21 से घटकर 18 हुई।"),
"G24#0": ([("Assembly", "Assembly (विधानसभा)"), ("Delhi", "Delhi (दिल्ली)"), ("Puducherry", "Puducherry (पुडुचेरी)")],
 "अपनी विधानसभा वाला छोटा तटीय केंद्र-शासित प्रदेश दिल्ली और J&K के साथ जुड़ता है — पुडुचेरी।"),
"G25#0": ([("Councils", "Councils (परिषदें)"), ("Karnataka", "Karnataka (कर्नाटक)"), ("Andhra Pradesh", "Andhra Pradesh (आंध्र प्रदेश)"), ("Telangana", "Telangana (तेलंगाना)"), ("Bihar", "Bihar (बिहार)"), ("Uttar Pradesh", "Uttar Pradesh (उत्तर प्रदेश)"), ("Maharashtra", "Maharashtra (महाराष्ट्र)")],
 "केसरिया चिह्नित छह राज्यों के पास ही परिषदें हैं — मानचित्र को ऊँची आवाज़ में पढ़ो: कर्नाटक, आंध्र प्रदेश, तेलंगाना, बिहार, उत्तर प्रदेश, महाराष्ट्र = KABUTAM।"),
"G26#0": ([("Article 360", "Article 360 (अनुच्छेद 360)"), ("emergency", "emergency (आपातकाल)")],
 "अनुच्छेद 360 सोया हुआ आपातकाल है: 352 और 356 सुर्ख़ियों में रहते हैं, 360 कभी लागू नहीं हुआ।"),
"G26#1": ([("Constitution of India", "Constitution of India (भारत का संविधान)"), ("Ambedkar", "Ambedkar (अंबेडकर)"), ("financial emergency", "financial emergency (वित्तीय आपातकाल)")],
 "भारत का संविधान, डॉ. बी. आर. अंबेडकर के चित्र सहित — अनुच्छेद 360 का वित्तीय आपातकाल अनुच्छेद 352/356 के विपरीत कभी घोषित नहीं हुआ।"),
"G27#0": ([("New Delhi", "New Delhi (नई दिल्ली)"), ("Parliament", "Parliament (संसद)"), ("President", "President (राष्ट्रपति)"), ("Lok Sabha", "Lok Sabha (लोकसभा)"), ("Rajya Sabha", "Rajya Sabha (राज्यसभा)")],
 "नई दिल्ली का नया संसद भवन (पीछे पुराना गोलाकार कक्ष) — संसद = राष्ट्रपति + लोकसभा + राज्यसभा।"),
"G29#0": ([("Bihar", "Bihar (बिहार)"), ("panchayats", "panchayats (पंचायतें)")],
 "बिहार एक-तिहाई नियम से सीधे पंचायतों में आधी महिलाओं पर कूद गया (2006) — ऐसा करने वाला पहला राज्य।"),
"G30#0": ([("Harshavardhana", "Harshavardhana (हर्षवर्धन)"), ("Sakalottarapathanatha", "Sakalottarapathanatha (सकलोत्तरापथनाथ)")],
 "हर्षवर्धन का एक कलाकार द्वारा बनाया चित्र — 'सकलोत्तरापथनाथ' की उपाधि, अर्थात पूरे उत्तर के स्वामी।"),
"G32#0": ([("Pune", "Pune (पुणे)"), ("Gokhale", "Gokhale (गोखले)"), ("Servants of India Society", "Servants of India Society (सर्वेंट्स ऑफ़ इंडिया सोसाइटी)")],
 "पुणे, 1905 — गोखले (दाएँ, शॉल में) ने राष्ट्रीय सेवा के लिए युवाओं को प्रशिक्षित करने हेतु सर्वेंट्स ऑफ़ इंडिया सोसाइटी की स्थापना की।"),
"G33#0": ([("Tilak", "Tilak (तिलक)"), ("pagdi", "pagdi (पगड़ी)"), ("Home Rule League", "Home Rule League (होम रूल लीग)"), ("Annie Besant", "Annie Besant (एनी बेसेंट)")],
 "लाल पगड़ी पहने लोकमान्य तिलक — उनकी होम रूल लीग अप्रैल 1916 में शुरू हुई; एनी बेसेंट की उस सितंबर में आई।"),
"G34#0": ([("Deshbandhu Das", "Deshbandhu Das (देशबंधु दास)"), ("Motilal Nehru", "Motilal Nehru (मोती लाल नेहरू)"), ("Swaraj Party", "Swaraj Party (स्वराज पार्टी)")],
 "देशबंधु दास (गोल चश्मा) और मोती लाल नेहरू (बड़ी मूँछें) ने 1923 में स्वराज पार्टी की स्थापना की — दास इसके पहले अध्यक्ष थे।"),
"G36#0": ([("Lord North", "Lord North (लॉर्ड नॉर्थ)"), ("prime minister", "prime minister (प्रधानमंत्री)"), ("Regulating Act", "Regulating Act (रेग्युलेटिंग एक्ट)"), ("East India Company", "East India Company (ईस्ट इंडिया कंपनी)")],
 "लॉर्ड नॉर्थ — ब्रिटेन के प्रधानमंत्री, जब 1773 में ईस्ट इंडिया कंपनी पर अंकुश लगाने के लिए रेग्युलेटिंग एक्ट पारित हुआ।"),
"G37#0": ([("Lord Canning", "Lord Canning (लॉर्ड कैनिंग)"), ("Governor-General", "Governor-General (गवर्नर-जनरल)"), ("General Service (Enlistment) Act", "General Service (Enlistment) Act (जनरल सर्विस एक्ट)")],
 "लॉर्ड कैनिंग — जनरल सर्विस (भर्ती) एक्ट, 1856–57 के दौर के गवर्नर-जनरल।"),
"G38#0": ([("Deccan", "Deccan (दक्कन)"), ("black soil", "black soil (काली मिट्टी)"), ("cotton", "cotton (कपास)")],
 "बिंदीदार दक्कन क्षेत्र बेसाल्ट लावा-चट्टान वाले इलाके पर बैठा है; काली मिट्टी स्पंज की तरह नमी सोखकर रखती है — कपास की पसंदीदा मिट्टी।"),
"G39#0": ([("Palk Strait", "Palk Strait (पाक जलडमरूमध्य)"), ("Sri Lanka", "Sri Lanka (श्रीलंका)"), ("Chena", "Chena (चेना)"), ("Jhum", "Jhum (झूम)")],
 "पाक जलडमरूमध्य के ठीक पार: श्रीलंका अपनी स्थानांतरित खेती को 'चेना' कहता है (भारत के पूर्वोत्तर में इसका रूप झूम है)।"),
"G40#0": ([("monsoon", "monsoon (मानसून)")],
 "अफ़्रीकी मानसून = हवाएँ स्वयं ऋतुओं के साथ दिशा बदलती हैं (मौसमी पवन-परिवर्तन, स्थायी व्यापारिक पवनें नहीं)।"),
"G41#0": ([("Western Ghats", "Western Ghats (पश्चिमी घाट)"), ("Northeast", "Northeast (पूर्वोत्तर)")],
 "जहाँ वर्षा कभी सचमुच रुकती नहीं (200 सेमी से अधिक): पश्चिमी घाट की दीवार और पूरा पूर्वोत्तर।"),
"G42#0": ([("gopuram", "gopuram (गोपुरम)"), ("Meenakshi Temple", "Meenakshi Temple (मीनाक्षी मंदिर)"), ("Madurai", "Madurai (मदुरै)"), ("vimana", "vimana (विमान)")],
 "करीब से एक द्रविड़ गोपुरम — मदुरै का मीनाक्षी मंदिर। गोपुरम भव्य प्रवेश-द्वार मीनार है; विमान गर्भगृह के ऊपर का शिखर है।"),
"G43#0": ([("equator", "equator (भूमध्य रेखा)"), ("Amazon", "Amazon (अमेज़न)"), ("Brazil", "Brazil (ब्राज़ील)"), ("Congo", "Congo (कांगो)")],
 "'Af' भूमध्य रेखा के कंधों पर रहता है — अमेज़न (ब्राज़ील) और कांगो बेसिन, जहाँ हर महीने वर्षा होती है।"),
"G44#0": ([("Kanger Valley", "Kanger Valley (कांगर घाटी)"), ("Bastar", "Bastar (बस्तर)"), ("Chhattisgarh", "Chhattisgarh (छत्तीसगढ़)")],
 "कांगर घाटी राष्ट्रीय उद्यान बस्तर के वनाच्छादित दक्षिण-पूर्व में छिपा है — छत्तीसगढ़।"),
"G45#0": ([("Bay of Bengal", "Bay of Bengal (बंगाल की खाड़ी)"), ("Jarawa", "Jarawa (जारवा)"), ("Andaman & Nicobar", "Andaman & Nicobar (अंडमान और निकोबार)")],
 "आँखों को बंगाल की खाड़ी में दूर दक्षिण-पूर्व तक ले जाओ — जारवा क्षेत्र अंडमान और निकोबार द्वीपसमूह है।"),
"G46#0": ([("Hajipur/Sonepur", "Hajipur/Sonepur (हाजीपुर/सोनपुर)"), ("Gandak", "Gandak (गंडक)"), ("Nepal", "Nepal (नेपाल)"), ("Ganga", "Ganga (गंगा)")],
 "हाजीपुर/सोनपुर पर गंडक नेपाल से अपनी लंबी यात्रा समाप्त कर गंगा में मिल जाती है।"),
"G47#0": ([("Brundtland", "Brundtland (ब्रुंडटलैंड)"), ("Rio", "Rio (रियो)"), ("Agenda 21", "Agenda 21 (एजेंडा 21)")],
 "ब्रुंडटलैंड एक पंक्ति में — 'आज हमारी ज़रूरतें, कल उनकी ज़रूरतें' (1987; रियो का एजेंडा 21 1992 में आया)।"),
"G48#0": ([("Adam Smith", "Adam Smith (एडम स्मिथ)"), ("Wealth of Nations", "Wealth of Nations (वेल्थ ऑफ़ नेशन्स)"), ("economics", "economics (अर्थशास्त्र)")],
 "एडम स्मिथ — 'द वेल्थ ऑफ़ नेशन्स' (1776) ने आधुनिक अर्थशास्त्र की नींव रखी।"),
"G53#0": ([("Sodium", "Sodium (सोडियम)"), ("kerosene", "kerosene (केरोसिन/मिट्टी का तेल)")],
 "सोडियम (बाएँ जार) केरोसिन में रखा है — चाकू से काटने योग्य नरम, और तेल में इसलिए रखा जाता है क्योंकि यह हवा और पानी से अभिक्रिया करता है।"),
"G56#0": ([("Bhand Pather", "Bhand Pather (भांड पाथेर)"), ("J&K", "J&K (जम्मू और कश्मीर)")],
 "भांड पाथेर जम्मू और कश्मीर का अपना पारंपरिक लोक नाट्य है — नाम को उत्तरी केंद्र-शासित प्रदेश पर पिन करो।"),
"G57#0": ([("classical-language", "classical-language (शास्त्रीय भाषा)"), ("Tamil", "Tamil (तमिल)"), ("Sanskrit", "Sanskrit (संस्कृत)"), ("Telugu", "Telugu (तेलुगु)"), ("Kannada", "Kannada (कन्नड़)")],
 "पहला शास्त्रीय-भाषा ताज (2004) दक्षिण गया — तमिल, संस्कृत, तेलुगु और कन्नड़ से आगे।"),
"G58#0": ([("Aryabhata", "Aryabhata (आर्यभट)"), ("satellite", "satellite (उपग्रह)")],
 "1970 के दशक में वास्तविक आर्यभट उपग्रह — 19 अप्रैल 1975 को प्रक्षेपित, भारत का पहला उपग्रह।"),
"G59#0": ([("Sachin", "Sachin (सचिन)"), ("cricketer", "cricketer (क्रिकेटर)"), ("Bharat Ratna", "Bharat Ratna (भारत रत्न)")],
 "भारत की नीली जर्सी में सचिन — भारत रत्न पाने वाले एकमात्र क्रिकेटर (2014)।"),
"G60#0": ([("Bihar", "Bihar (बिहार)"), ("Ramdhari Singh Dinkar", "Ramdhari Singh Dinkar (रामधारी सिंह दिनकर)")],
 "बिहार के राष्ट्रकवि रामधारी सिंह दिनकर हैं — मानचित्र पर राज्य, नीचे कवि।"),
"G61#0": ([("Birsa Munda", "Birsa Munda (बिरसा मुंडा)"), ("Ulihatu", "Ulihatu (उलिहातु)"), ("Ranchi", "Ranchi (राँची)"), ("Janjatiya Gaurav Divas", "Janjatiya Gaurav Divas (जनजातीय गौरव दिवस)")],
 "बिरसा मुंडा का जन्म राँची के पास उलिहातु में हुआ (मानचित्र) — उनका जन्मदिन, 15 नवंबर, जनजातीय गौरव दिवस है।"),
"G62#0": ([("Ashoka–Kirti–Shaurya", "Ashoka–Kirti–Shaurya (अशोक–कीर्ति–शौर्य)"), ("Param/Maha/Vir", "Param/Maha/Vir (परम/महा/वीर)")],
 "शांति-काल की तिकड़ी अशोक–कीर्ति–शौर्य सभी नरम और शांतिपूर्ण शब्दों से शुरू होती है; परम/महा/वीर युद्ध से जुड़े हैं।"),
"G62#1": ([("Ashoka Chakra", "Ashoka Chakra (अशोक चक्र)"), ("medal", "medal (पदक)"), ("Kirti", "Kirti (कीर्ति)"), ("Shaurya", "Shaurya (शौर्य)")],
 "अशोक चक्र पदक, अग्रभाग और पृष्ठभाग — सर्वोच्च शांति-कालीन वीरता सम्मान, कीर्ति और शौर्य से ऊपर।"),
"G64#0": ([("agri-voltaic", "agri-voltaic (एग्री-वोल्टाइक)"), ("Uttar Pradesh", "Uttar Pradesh (उत्तर प्रदेश)")],
 "खेत और सौर पैनल एक ही भूमि साझा करते हुए — उत्तर प्रदेश को पहला एग्री-वोल्टाइक राज्य बताया गया है।"),
"G65#0": ([("Tagore", "Tagore (टैगोर)"), ("Gitanjali", "Gitanjali (गीतांजलि)"), ("Nobel", "Nobel (नोबेल)")],
 "टैगोर — 'गीतांजलि' ने उन्हें 1913 का नोबेल दिलाया, साहित्य में किसी ग़ैर-यूरोपीय के लिए पहला।"),
"G66#0": ([("Chidambaram", "Chidambaram (चिदंबरम)"), ("Thillai Nataraj", "Thillai Nataraj (थिल्लै नटराज)"), ("Shiva", "Shiva (शिव)"), ("Nataraja", "Nataraja (नटराज)"), ("Bharatanatyam", "Bharatanatyam (भरतनाट्यम)"), ("gopurams", "gopurams (गोपुरमों)")],
 "चिदंबरम का थिल्लै नटराज मंदिर — यहाँ शिव नटराज के रूप में नृत्य करते हैं, और उनके गोपुरमों पर 108 भरतनाट्यम मुद्राएँ उकेरी हैं।"),
"G68#0": ([("**S**ave", "**S**ave (सेव)")],
 "Ctrl + S: **S** का अर्थ सचमुच **S**ave (सेव) है।"),
"G69#0": ([("**A**ll", "**A**ll (ऑल)")],
 "Ctrl + A: **A** का अर्थ **A**ll (ऑल) है — एक साथ सब कुछ चुनो।"),
"G70#0": ([("Save As", "Save As (सेव ऐज़)")],
 "F12 — 'नए नाम से फ़ाइल रखो' सोचो: Save As (सेव ऐज़)।"),
"G74#0": ([("Ken Thompson", "Ken Thompson (केन थॉम्पसन)"), ("Dennis Ritchie", "Dennis Ritchie (डेनिस रिची)"), ("Unix", "Unix (यूनिक्स)"), ("Bell Labs", "Bell Labs (बेल लैब्स)")],
 "केन थॉम्पसन (खड़े) डेनिस रिची के साथ 1972 में बेल लैब्स के PDP-11 पर — यूनिक्स 1969 में यहाँ बना।"),
"G75#0": ([("Bihar", "Bihar (बिहार)"), ("Delhi", "Delhi (दिल्ली)")],
 "हर वर्ग किलोमीटर में 1,106 लोग — बिहार सबसे घना *राज्य* है (केवल दिल्ली, एक केंद्र-शासित प्रदेश, अधिक घना है)।"),
"G77#0": ([("National Film Awards", "National Film Awards (राष्ट्रीय फ़िल्म पुरस्कार)"), ("President", "President (राष्ट्रपति)"), ("Article 370", "Article 370 (अनुच्छेद 370)"), ("Best Feature Film", "Best Feature Film (सर्वश्रेष्ठ फ़ीचर फ़िल्म)")],
 "राष्ट्रीय फ़िल्म पुरस्कार समारोह, जहाँ राष्ट्रपति सम्मान प्रदान करते हैं — 72वें पुरस्कारों में सर्वश्रेष्ठ फ़ीचर फ़िल्म 'अनुच्छेद 370' रही।"),
"G78#0": ([("Mammootty", "Mammootty (मम्मूट्टी)"), ("Bramayugam", "Bramayugam (ब्रह्मायुगम)"), ("Kartik Aaryan", "Kartik Aaryan (कार्तिक आर्यन)"), ("Chandu Champion", "Chandu Champion (चांडू चैंपियन)"), ("Best Actor", "Best Actor (सर्वश्रेष्ठ अभिनेता)")],
 "एक साझा ताज: मम्मूट्टी ('ब्रह्मायुगम') और कार्तिक आर्यन ('चांडू चैंपियन') — दो चेहरे, एक सर्वश्रेष्ठ अभिनेता पुरस्कार।"),
"G79#0": ([("Anant Nag", "Anant Nag (अनंत नाग)"), ("Kannada", "Kannada (कन्नड़)"), ("Dadasaheb Phalke Award", "Dadasaheb Phalke Award (दादासाहेब फाल्के पुरस्कार)"), ("National Film Awards", "National Film Awards (राष्ट्रीय फ़िल्म पुरस्कार)")],
 "अनंत नाग — कन्नड़ सिनेमा के वरिष्ठ अभिनेता को 72वें राष्ट्रीय फ़िल्म पुरस्कारों में दादासाहेब फाल्के पुरस्कार मिला।"),
"G80#0": ([("Curzon", "Curzon (कर्ज़न)"), ("Viceroy", "Viceroy (वायसराय)"), ("Bengal", "Bengal (बंगाल)")],
 "पूर्ण वायसराय वेशभूषा में कर्ज़न — 16 अक्टूबर 1905 को बंगाल का विभाजन करने वाले वायसराय।"),
"G81#0": ([("Tocopherol", "Tocopherol (टोकोफ़ेरॉल)"), ("skin", "skin (त्वचा)"), ("vitamin E", "vitamin E (विटामिन E)")],
 "टोकोफ़ेरॉल 'toco' से शुरू होता है, जो 'touch'/त्वचा की प्रतिध्वनि है — विटामिन E, सौंदर्य विटामिन।"),
"G83#0": ([("Chilika", "Chilika (चिल्का)"), ("Odisha", "Odisha (ओडिशा)"), ("lagoon", "lagoon (लैगून)"), ("Ramsar", "Ramsar (रामसर)")],
 "चिल्का ओडिशा के तट पर फैली है — भारत की सबसे बड़ी खारे पानी की लैगून और पहला रामसर स्थल (1981)।"),
"G85#0": ([("Chauri Chaura", "Chauri Chaura (चौरी चौरा)"), ("Gorakhpur", "Gorakhpur (गोरखपुर)"), ("Gandhi", "Gandhi (गांधी)"), ("Non-Cooperation Movement", "Non-Cooperation Movement (असहयोग आंदोलन)")],
 "चौरी चौरा, गोरखपुर — 4 फ़रवरी 1922 को एक हिंसक चिंगारी, और गांधी ने असहयोग आंदोलन रोक दिया।"),
"G85#1": ([("Mahatma Gandhi", "Mahatma Gandhi (महात्मा गांधी)"), ("Chauri Chaura", "Chauri Chaura (चौरी चौरा)"), ("Non-Cooperation Movement", "Non-Cooperation Movement (असहयोग आंदोलन)")],
 "महात्मा गांधी — चौरी चौरा की घटना (4 फ़रवरी 1922) के बाद उन्होंने असहयोग आंदोलन पूरी तरह वापस ले लिया।"),
"G86#0": ([("Swaminathan", "Swaminathan (स्वामीनाथन)"), ("Green Revolution", "Green Revolution (हरित क्रांति)"), ("wheat", "wheat (गेहूँ)")],
 "कृषि-विज्ञान कांग्रेस में डॉ. स्वामीनाथन — भारत की हरित क्रांति के जनक (गेहूँ, 1966–67)।"),
"G90#0": ([("Punjab", "Punjab (पंजाब)"), ("Ghadar Party", "Ghadar Party (ग़दर पार्टी)"), ("San Francisco", "San Francisco (सान फ्रांसिस्को)")],
 "पंजाब से एक महासागर दूर: ग़दर पार्टी की स्थापना 1 नवंबर 1913 को सान फ्रांसिस्को में हुई।"),
"G92#0": ([("Mumbai", "Mumbai (मुंबई)"), ("Atmaram Pandurang", "Atmaram Pandurang (आत्माराम पांडुरंग)"), ("Prarthana Samaj", "Prarthana Samaj (प्रार्थना समाज)")],
 "मुंबई, 1867 — आत्माराम पांडुरंग का प्रार्थना समाज सामाजिक सुधार के लिए प्रार्थना करता और कार्य करता था।"),
"G92#1": ([("Atmaram Pandurang", "Atmaram Pandurang (आत्माराम पांडुरंग)"), ("Mumbai", "Mumbai (मुंबई)"), ("Prarthana Samaj", "Prarthana Samaj (प्रार्थना समाज)")],
 "डॉ. आत्माराम पांडुरंग — मुंबई के प्रार्थना समाज के संस्थापक (1867)।"),
"G94#0": ([("passes", "passes (दर्रे)"), ("Himachal", "Himachal (हिमाचल)"), ("Shipki La", "Shipki La (शिपकी ला)"), ("Rohtang", "Rohtang (रोहतांग)"), ("Jalori", "Jalori (जलोरी)"), ("Nathu La", "Nathu La (नाथू ला)"), ("Sikkim", "Sikkim (सिक्किम)")],
 "तीन दर्रे हिमाचल में एक-दूसरे के पास जमा हैं (शिपकी ला, रोहतांग, जलोरी) — नाथू ला दूर-पूर्वी अलग-थलग दर्रा है, सिक्किम में।"),
"G95#0": ([("Stomata", "Stomata (स्टोमेटा/रंध्र)"), ("microscope", "microscope (सूक्ष्मदर्शी)"), ("carbon dioxide", "carbon dioxide (कार्बन डाइऑक्साइड)"), ("oxygen", "oxygen (ऑक्सीजन)")],
 "सूक्ष्मदर्शी के नीचे स्टोमेटा (रंध्र), खुलते और बंद होते हुए — पौधे इन छिद्रों से कार्बन डाइऑक्साइड लेते हैं और ऑक्सीजन छोड़ते हैं।"),
"G96#0": ([("Lumbini", "Lumbini (लुंबिनी)"), ("Bodh Gaya", "Bodh Gaya (बोधगया)"), ("Sarnath", "Sarnath (सारनाथ)"), ("Varanasi", "Varanasi (वाराणसी)"), ("Kushinagar", "Kushinagar (कुशीनगर)")],
 "जीवन-क्रम में चलो: जन्म लुंबिनी, ज्ञान बोधगया, तारे से चिह्नित पहला उपदेश सारनाथ (वाराणसी के पास), महापरिनिर्वाण कुशीनगर।"),
"G97#0": ([("Shubhanshu", "Shubhanshu (शुभांशु)"), ("Axiom", "Axiom (एक्सिओम)"), ("astronaut", "astronaut (अंतरिक्ष यात्री)"), ("Ashoka Chakra", "Ashoka Chakra (अशोक चक्र)")],
 "अपने Axiom सूट में लहराते शुभांशु — ISS पर भारत के अंतरिक्ष यात्री, जिन्हें अशोक चक्र से सम्मानित किया गया (2026), जैसा बताया गया है।"),
"G99#0": ([("Malviya", "Malviya (मालवीय)"), ("turban", "turban (पगड़ी)"), ("Satyameva Jayate", "Satyameva Jayate (सत्यमेव जयते)"), ("Gandhi", "Gandhi (गांधी)")],
 "सफ़ेद पगड़ी पहने मालवीय — 'सत्यमेव जयते' अपनी प्रसिद्धि गांधी को नहीं, उन्हें ऋणी है।"),
"G101#0": ([("Shaukat Ali", "Shaukat Ali (शौकत अली)"), ("Mohammad Ali", "Mohammad Ali (मोहम्मद अली)"), ("Khilafat Movement", "Khilafat Movement (ख़िलाफ़त आंदोलन)")],
 "शौकत अली — अपने भाई मोहम्मद अली के साथ उन्होंने हिंदू-मुस्लिम एकता के लिए ख़िलाफ़त आंदोलन का नेतृत्व किया।"),
"G103#0": ([("Panipat", "Panipat (पानीपत)"), ("Haryana", "Haryana (हरियाणा)"), ("Ahmad Shah Abdali", "Ahmad Shah Abdali (अहमद शाह अब्दाली)"), ("Marathas", "Marathas (मराठे)")],
 "हरियाणा का पानीपत — अहमद शाह अब्दाली ने 14 जनवरी 1761 को यहाँ मराठों को कुचला।"),
"G105#0": ([("MPC", "MPC (मौद्रिक नीति समिति)"), ("RBI", "RBI (भारतीय रिज़र्व बैंक)"), ("Governor", "Governor (गवर्नर)")],
 "MPC = 6 सदस्य: तीन RBI से (गवर्नर अध्यक्षता करते हैं) और तीन सरकार के नामित सदस्य।"),
"G105#1": ([("RBI", "RBI (भारतीय रिज़र्व बैंक)"), ("Mumbai", "Mumbai (मुंबई)"), ("Monetary Policy Committee", "Monetary Policy Committee (मौद्रिक नीति समिति)"), ("Governor", "Governor (गवर्नर)")],
 "मुंबई स्थित RBI टावर — इसकी मौद्रिक नीति समिति में छह सदस्य हैं: तीन RBI से (गवर्नर अध्यक्षता करते हैं) और तीन सरकार से।"),
"G109#0": ([("Lahore", "Lahore (लाहौर)"), ("Ravi", "Ravi (रावी)"), ("Nehru", "Nehru (नेहरू)"), ("Purna Swaraj", "Purna Swaraj (पूर्ण स्वराज)"), ("Pakistan", "Pakistan (पाकिस्तान)")],
 "रावी पर लाहौर: दिसंबर 1929 में युवा नेहरू (नीचे, 1906 के चित्र में) ने यहाँ अध्यक्षता की और पूर्ण स्वराज घोषित हुआ — आज लाहौर पाकिस्तान में है।"),
"G111#0": ([("Trimbak", "Trimbak (त्र्यंबक)"), ("Nashik", "Nashik (नाशिक)"), ("Dakshin Ganga", "Dakshin Ganga (दक्षिण गंगा)")],
 "त्र्यंबक (नाशिक) से समुद्र तक नीली रेखा का पीछा करो — लगभग 1,465 किमी, 'दक्षिण गंगा'।"),
"G112#0": ([("concave lens", "concave lens (अवतल लेंस)"), ("near-sightedness (myopia)", "near-sightedness (निकट दृष्टि) (myopia (मायोपिया))")],
 "अवतल लेंस से किरणें (OpenStax आरेख): निकट-दृष्टि (मायोपिया) अवतल लेंस से ठीक होती है।"),
"G114#0": ([("INS Dunagiri", "INS Dunagiri (INS दूनागिरी)"), ("Project 17A", "Project 17A (प्रोजेक्ट 17A)"), ("stealth frigate", "stealth frigate (स्टील्थ फ्रिगेट)")],
 "समुद्र में INS दूनागिरी (F36) — 2026 में शामिल एक प्रोजेक्ट 17A स्टील्थ फ्रिगेट।"),
"G115#0": ([("Bhognadih", "Bhognadih (भोगनाडीह)"), ("Sahibganj", "Sahibganj (साहिबगंज)"), ("Jharkhand", "Jharkhand (झारखंड)"), ("Sidhu", "Sidhu (सिद्धू)"), ("Kanhu", "Kanhu (कान्हू)"), ("Santhal Hul", "Santhal Hul (संथाल हुल)")],
 "झारखंड के साहिबगंज का भोगनाडीह — सिद्धू और कान्हू ने 1855 में यहाँ संथाल हुल खड़ा किया।"),
"G117#0": ([("Tamil palm-leaf manuscript", "Tamil palm-leaf manuscript (तमिल ताड़पत्र पांडुलिपि)"), ("Tolkappiyam", "Tolkappiyam (तोलकाप्पियम)"), ("Tamil grammar", "Tamil grammar (तमिल व्याकरण)")],
 "तोलकाप्पियम की एक तमिल ताड़पत्र पांडुलिपि — सबसे पुराना तमिल व्याकरण, अक्षरों, शब्दों और विषय-वस्तु वाले भागों में।"),
"G121#0": ([("London", "London (लंदन)"), ("Naoroji", "Naoroji (नौरोजी)"), ("East India Association", "East India Association (ईस्ट इंडिया एसोसिएशन)")],
 "लंदन, 1866: नौरोजी (नीचे) ने साम्राज्यवादी राजधानी में ही ईस्ट इंडिया एसोसिएशन की स्थापना की।"),
"G122#0": ([("Bankim Chandra Chatterjee", "Bankim Chandra Chatterjee (बंकिम चंद्र चटर्जी)"), ("Anandamath", "Anandamath (आनंदमठ)"), ("Vande Mataram", "Vande Mataram (वंदे मातरम)")],
 "बंकिम चंद्र चटर्जी — उनके 'आनंदमठ' (1882) में 'वंदे मातरम' है।"),
"G125#0": ([("**M**aharashtra", "**M**aharashtra (महाराष्ट्र)"), ("Khelo", "Khelo (खेलो)"), ("medals", "medals (पदक)")],
 "**म**हाराष्ट्र ने **अ**धिकतम लिया — 143 पदक, खेलो 2026 तालिका में सबसे ऊपर।"),
"R1#0": ([("Gaya", "Gaya (गया)"), ("Bihar", "Bihar (बिहार)"), ("inscription", "inscription (शिलालेख)"), ("Yajnavarman", "Yajnavarman (यज्ञवर्मन)")],
 "दक्षिण बिहार का गया — इसका 554 ई. का शिलालेख यज्ञवर्मन से जुड़ा है।"),
"R3#0": ([("Maski", "Maski (मास्की)"), ("Raichur", "Raichur (रायचूर)"), ("Karnataka", "Karnataka (कर्नाटक)"), ("Ashoka edict", "Ashoka edict (अशोक शिलालेख)")],
 "कर्नाटक के रायचूर क्षेत्र का मास्की — इसका प्रमुख अशोक शिलालेख 1915 में ही सामने आया।"),
"R5#0": ([("Goa", "Goa (गोवा)"), ("ST sex ratio", "ST (अनुसूचित जनजाति) sex ratio (लिंग अनुपात)"), ("Census 2011", "Census 2011 (जनगणना 2011)")],
 "छोटा गोवा, बड़ा अनुपात: ST लिंग अनुपात 1,046 (जनगणना 2011)।"),
"R9#0": ([("freezing", "freezing (जमाव बिंदु)")],
 "0.01 °C — जमाव बिंदु से एक बाल ऊपर, वह एकमात्र बिंदु जहाँ बर्फ़, तरल जल और वाष्प एक साथ रहते हैं।"),
"R17#0": ([("Chief Justice John Marshall", "Chief Justice John Marshall (मुख्य न्यायाधीश जॉन मार्शल)"), ("US Supreme Court", "US Supreme Court (अमेरिका का सर्वोच्च न्यायालय)"), ("Marbury v. Madison", "Marbury v. Madison (मार्बरी बनाम मैडिसन)"), ("judicial review", "judicial review (न्यायिक पुनरावलोकन)")],
 "अमेरिका के सर्वोच्च न्यायालय के मुख्य न्यायाधीश जॉन मार्शल — 'मार्बरी बनाम मैडिसन' (1803) ने न्यायिक पुनरावलोकन को आधारशिला बनाया।"),
"R18#0": ([("Kerala", "Kerala (केरल)"), ("Malé", "Malé (माले)"), ("BIMSTEC", "BIMSTEC (बिम्सटेक)"), ("Maldives", "Maldives (मालदीव)")],
 "केरल के आगे दक्षिण में माले तक जाओ — BIMSTEC की फ़रवरी 2025 की मंत्री-परिषद बैठक मालदीव में हुई।"),
}

DEV = re.compile(r"[\u0900-\u097F]")


def main():
    text = open(MD, encoding="utf-8").read()
    if DEV.search(text):
        print("ABORT: Devanagari already present — batch 3 already applied?",
              file=sys.stderr)
        return 1
    lines = text.split("\n")
    out = []
    current = None
    cap_idx = {}
    seen = set()
    missed_gloss = []
    in_details = False
    for ln in lines:
        m = re.match(r"\*\*([GR]\d+)\.\*\*", ln)
        if m:
            current = m.group(1)
        if ln.strip() == "<details>":
            in_details = True
        elif ln.strip() == "</details>":
            in_details = False
        is_caption = (
            in_details and ln.strip()
            and not ln.strip().startswith("<")
            and not ln.strip().startswith("<summary>")
            and not ln.strip().startswith("**Answer:")
            and not ln.strip().startswith("![")
        )
        if is_caption:
            n = cap_idx.get(current, 0)
            cap_idx[current] = n + 1
            key = f"{current}#{n}"
            if key not in DATA:
                print(f"ABORT: no DATA for caption {key}: {ln[:90]}",
                      file=sys.stderr)
                return 1
            seen.add(key)
            glossed = ln
            for find, repl in DATA[key][0]:
                if find not in glossed:
                    missed_gloss.append((key, find))
                else:
                    glossed = glossed.replace(find, repl, 1)
            out.append(glossed)
            out.append("")
            out.append(DATA[key][1])
        else:
            out.append(ln)
    unused = [k for k in DATA if k not in seen]
    if unused:
        print(f"ABORT: DATA entries never used: {unused}", file=sys.stderr)
        return 1
    if missed_gloss:
        print("WARNING: gloss anchors not found (left unglossed):")
        for k, f in missed_gloss:
            print(f"  {k}: {f!r}")
    open(MD, "w", encoding="utf-8").write("\n".join(out))
    print(f"bilingual captions done: {len(seen)} captions over "
          f"{len(cap_idx)} questions; missed glosses: {len(missed_gloss)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
