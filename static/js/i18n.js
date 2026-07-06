// static/js/i18n.js — Full-page multilingual translation (EN / TA / HI / TE)
// Covers all pages: base, category, students, login, dashboard, schemes

const I18N = {
  en: {
    // App
    app_name:"SchemeConnect",
    // Topbar & Logo
    topbar_title:"Government of India | Official Scheme Portal",
    logo_sub:"AI-Powered Scheme Assistant",
    // Navigation
    nav_dashboard:"Dashboard", nav_schemes:"All Schemes", nav_students:"Students",
    nav_all_schemes_link:"All Schemes",
    nav_all_scholarships:"All Scholarships", nav_my_profile:"My Profile",
    nav_saved:"Saved Schemes", nav_applications:"My Applications",
    nav_logout:"Logout", nav_login:"Login", nav_register:"Register",
    nav_search:"Search",
    nav_ai_chat:"AI Chat",
    // Chatbot page
    new_chat:"New Conversation",
    today_label:"Today",
    chat_hint:"Press Enter to send · Shift+Enter for new line · 🎤 for voice",
    footer_info:"For informational purposes only | Official info at india.gov.in",
    // Search bar
    search_bar_placeholder:"Search schemes — type a name, category, or keyword...",
    scheme_search_placeholder:"Search schemes by name, category or keyword...",
    // Dashboard
    dashboard_hello:"Hello", dashboard_sub:"Your AI-matched government scheme recommendations",
    stat_matched:"Matched Schemes", stat_saved:"Saved", stat_applied:"Applications", stat_categories:"Top Categories",
    your_schemes:"Your Personalised Schemes", view_apply:"View & Apply",
    complete_profile:"Complete Profile for Personalised Results →",
    no_schemes_title:"No schemes matched yet",
    no_schemes_desc:"Complete your profile so our ML model can find the best schemes for you.",
    go_to_profile:"Update Profile",
    // Landing
    landing_title:"Find Government Schemes Made For You",
    landing_desc:"Our ML model analyses your profile and matches you with 500+ Central and State government schemes — instantly.",
    get_started:"Get Started Free", browse_schemes:"Browse All Schemes", how_it_works:"How It Works",
    // Schemes
    all_schemes_title:"All Government Schemes",
    all_schemes_sub:"Browse Central and State government schemes across all categories",
    scheme_search_placeholder:"Search schemes by name, category or keyword...",
    view_details:"View Details →", view_details_short:"Details →",
    save_scheme:"Save Scheme", apply_now:"Apply Now",
    eligibility:"Key Eligibility:", benefits:"Benefits", documents:"Documents Required",
    how_to_apply:"How to Apply", apply_wizard:"Application Guide",
    match_word:"Match", hero_schemes_word:"Schemes", schemes_word:"schemes", showing:"Showing",
    stat_available_schemes:"Available Schemes", stat_coverage:"Coverage", stat_free:"Free", stat_application:"Application",
    results_for:"Results for", clear_filter:"Clear",
    sidebar_categories:"Categories", personalised_matches:"Get Personalised Matches",
    login_for_ml:"Login and complete your profile to see ML-matched schemes just for you.",
    login_free:"Login Free →", no_schemes_clear:"Try a different search term or clear the filter.",
    // Category pages
    cat_all:"All", cat_health:"Health", cat_housing:"Housing", cat_agriculture:"Agriculture",
    cat_finance:"Finance", cat_social:"Social Welfare", cat_education:"Education",
    helplines:"Helplines", official_links:"Official Portals",
    showing_schemes:"Showing", schemes_found:"schemes",
    // Chatbot page
    chatbot_page_title:"SchemeConnect AI Assistant",
    chatbot_page_sub:"Ask in any language — Hindi, Tamil, Telugu or English",
    chatbot_start_btn:"Start a Conversation",
    // Profile
    profile_title:"My Profile", profile_sub:"Your profile is used by our ML model to find matching government schemes",
    personal_details:"Personal Details", socio_economic:"Socio-Economic Details", additional_flags:"Additional Details",
    age:"Age", gender:"Gender", state:"State", district:"District",
    annual_income:"Annual Income (₹)", occupation:"Occupation", category:"Social Category",
    is_student:"Currently a Student", is_bpl:"BPL Card Holder",
    is_disabled:"Person with Disability (PwD)", is_widow:"Widow / Single Mother", is_urban:"Urban Resident",
    save_analyse:"Save & Analyse Eligibility", cancel:"Cancel",
    // Students
    student_title:"Student Education Schemes",
    student_sub:"Scholarships, fellowships, and financial aid for students across India",
    all_scholarships:"All Scholarships", central_govt:"Central Govt", merit_based:"Merit-Based",
    sc_st_obc:"SC/ST/OBC", key_deadlines:"Key Deadlines", official_portals:"Official Portals",
    doc_checklist:"Document Checklist", nsp_portal_open:"NSP Portal Open",
    get_matched:"Get Matched Scholarships", login_free:"Login Free →",
    ready_to_apply:"Ready to Apply?", track_application:"📌 Track My Application",
    login_to_track:"Login to Track Application",
    ask_ai_desc:"Have questions? Ask our multilingual AI chatbot.",
    // Auth
    email:"Email Address", password:"Password", confirm_password:"Confirm Password", full_name:"Full Name",
    remember_me:"Remember me", login_btn:"Login", register_btn:"Create Account",
    no_account:"Don't have an account?", register_link:"Register here",
    login_sub:"Login to access personalised scheme recommendations",
    register_sub:"Join SchemeNavigator to find government schemes made for you",
    google_signin:"Continue with Google", or_email:"or sign in with email",
    google_note:"Google Sign-In not configured yet. Add credentials to .env",
    // Chatbot
    chat_placeholder:"Ask about any scheme...",
    chat_thinking:"Thinking...", chat_listening:"Listening...",
    chat_online:"Online · Multilingual",
    // Apply wizard
    wizard_title:"Application Guide", wizard_step:"Step",
    wizard_check:"Check Eligibility", wizard_docs:"Gather Documents",
    wizard_apply:"Submit Application", wizard_track:"Track Application",
    wizard_redirect:"Go to Official Portal →",
    // Footer
    footer_desc:"AI-powered portal to discover and apply for government schemes",
    quick_links:"Quick Links", helplines_footer:"Helplines",
  },

  ta: {
    app_name:"SchemeConnect",
    topbar_title:"இந்திய அரசு | அதிகாரப்பூர்வ திட்ட நாவிகேட்டர் போர்டல்",
    logo_sub:"AI-இயக்கப்படும் திட்ட உதவியாளர்",
    nav_dashboard:"டாஷ்போர்டு", nav_schemes:"அனைத்து திட்டங்கள்", nav_students:"மாணவர்கள்",
    nav_all_schemes_link:"அனைத்து திட்டங்கள்",
    nav_all_scholarships:"அனைத்து உதவித்தொகைகள்", nav_my_profile:"என் சுயவிவரம்",
    nav_saved:"சேமித்த திட்டங்கள்", nav_applications:"என் விண்ணப்பங்கள்",
    nav_logout:"வெளியேறு", nav_login:"உள்நுழை", nav_register:"பதிவு செய்",
    nav_search:"தேடு",
    search_bar_placeholder:"திட்டங்களை தேடுங்கள் — பெயர், வகை அல்லது முக்கிய வார்த்தை...",
    dashboard_hello:"வணக்கம்", dashboard_sub:"உங்களுக்கான AI-பொருத்தப்பட்ட திட்ட பரிந்துரைகள்",
    stat_matched:"பொருத்தப்பட்ட திட்டங்கள்", stat_saved:"சேமிக்கப்பட்டவை",
    stat_applied:"விண்ணப்பங்கள்", stat_categories:"முக்கிய வகைகள்",
    your_schemes:"உங்கள் தனிப்பயனாக்கப்பட்ட திட்டங்கள்", view_apply:"பார்க்க & விண்ணப்பிக்க",
    complete_profile:"தனிப்பயனாக்கப்பட்ட முடிவுகளுக்கு சுயவிவரத்தை பூர்த்தி செய்யுங்கள் →",
    no_schemes_title:"இன்னும் திட்டங்கள் பொருந்தவில்லை",
    no_schemes_desc:"உங்கள் சுயவிவரத்தை பூர்த்தி செய்யுங்கள், ML மாதிரி சிறந்த திட்டங்களை கண்டறியும்.",
    go_to_profile:"சுயவிவரத்தை புதுப்பிக்கவும்",
    landing_title:"உங்களுக்காக உருவாக்கப்பட்ட அரசாங்க திட்டங்களை கண்டறியுங்கள்",
    landing_desc:"எங்கள் ML மாதிரி உங்கள் சுயவிவரத்தை பகுப்பாய்வு செய்து 500+ திட்டங்களுடன் பொருத்துகிறது.",
    get_started:"இலவசமாக தொடங்கவும்", browse_schemes:"அனைத்து திட்டங்களையும் உலாவுங்கள்",
    how_it_works:"எப்படி வேலை செய்கிறது",
    all_schemes_title:"அனைத்து அரசாங்க திட்டங்கள்",
    all_schemes_sub:"அனைத்து வகைகளிலும் மத்திய மற்றும் மாநில அரசு திட்டங்களை உலாவுங்கள்",
    scheme_search_placeholder:"திட்டங்களை தேடுங்கள்...",
    view_details:"விவரங்கள் பார்க்க →", view_details_short:"விவரங்கள் →",
    save_scheme:"திட்டத்தை சேமி", apply_now:"இப்போது விண்ணப்பிக்கவும்",
    eligibility:"முக்கிய தகுதி:", benefits:"நன்மைகள்", documents:"தேவையான ஆவணங்கள்",
    how_to_apply:"விண்ணப்பிக்கும் முறை", apply_wizard:"விண்ணப்ப வழிகாட்டி",
    match_word:"போட்டி", hero_schemes_word:"திட்டங்கள்", schemes_word:"திட்டங்கள்", showing:"காட்டப்படுகின்றன",
    stat_available_schemes:"கிடைக்கும் திட்டங்கள்", stat_coverage:"வாய்ப்பு", stat_free:"இலவசம்", stat_application:"விண்ணப்பம்",
    results_for:"தேடல் காண்ணப்படுகிறது", clear_filter:"நீக்கு",
    sidebar_categories:"வகைகள்", personalised_matches:"தனிப்பயனாக்கப்பட்ட பைம்பெறுங்கள்",
    login_for_ml:"தொடர் உள்நுழைந்து உங்கள் சுயவிவரத்தை பூர்த்தி செய்து ML பொருத்தப்பட்ட திட்டங்களை பாருங்கள்.",
    login_free:"இலவசமாக உள்நுழையுங்கள் →",
    no_schemes_clear:"வேறு தேடல் வார்த்தையில் முயற்சியுங்கள் அல்லது தெளிவுபடுத்துங்கள்.",
    chatbot_page_title:"SchemeConnect AI உதவியாளர்",
    chatbot_page_sub:"எந்த மொழியிலும் கேளுங்கள் — தமிழ், ஹிந்தி, தெலுங்கு மற்றும் ஆங்கிலம்",
    nav_ai_chat:"AI சாட்",
    cat_all:"அனைத்தும்", cat_health:"சுகாதாரம்", cat_housing:"வீட்டுவசதி",
    cat_agriculture:"வேளாண்மை", cat_finance:"நிதி", cat_social:"சமூக நலன்",
    cat_education:"கல்வி", helplines:"உதவி எண்கள்", official_links:"அதிகாரப்பூர்வ போர்டல்கள்",
    showing_schemes:"காட்டப்படுகின்றன", schemes_found:"திட்டங்கள்",
    profile_title:"என் சுயவிவரம்",
    profile_sub:"உங்கள் சுயவிவரம் பொருந்தும் திட்டங்களை கண்டறிய பயன்படுகிறது",
    personal_details:"தனிப்பட்ட விவரங்கள்", socio_economic:"சமூக-பொருளாதார விவரங்கள்",
    additional_flags:"கூடுதல் விவரங்கள்",
    age:"வயது", gender:"பால்", state:"மாநிலம்", district:"மாவட்டம்",
    annual_income:"வருடாந்திர வருமானம் (₹)", occupation:"தொழில்", category:"சமூக வகை",
    is_student:"தற்போது மாணவர்", is_bpl:"BPL அட்டை வைத்திருப்பவர்",
    is_disabled:"மாற்றுத்திறனாளி (PwD)", is_widow:"விதவை / தனி தாய்", is_urban:"நகர்ப்புற குடியிருப்பாளர்",
    save_analyse:"சேமி & தகுதியை பகுப்பாய்வு செய்", cancel:"ரத்து செய்",
    student_title:"மாணவர் கல்வி திட்டங்கள்",
    student_sub:"இந்தியா முழுவதும் உள்ள மாணவர்களுக்கான உதவித்தொகைகள் மற்றும் நிதி உதவி",
    all_scholarships:"அனைத்து உதவித்தொகைகள்", central_govt:"மத்திய அரசு", merit_based:"திறன் அடிப்படை",
    sc_st_obc:"SC/ST/OBC", key_deadlines:"முக்கிய கடைசி நாட்கள்", official_portals:"அதிகாரப்பூர்வ போர்டல்கள்",
    doc_checklist:"ஆவண பட்டியல்", nsp_portal_open:"NSP போர்டல் திறந்துள்ளது",
    get_matched:"பொருத்தப்பட்ட உதவித்தொகைகள் பெறுங்கள்", login_free:"இலவசமாக உள்நுழைக →",
    ready_to_apply:"விண்ணப்பிக்க தயாரா?", track_application:"📌 என் விண்ணப்பத்தை கண்காணிக்க",
    login_to_track:"கண்காணிக்க உள்நுழையுங்கள்",
    ask_ai_desc:"கேள்விகள் உள்ளதா? பன்மொழி AI சாட்பாட்டை கேளுங்கள்.",
    email:"மின்னஞ்சல் முகவரி", password:"கடவுச்சொல்", confirm_password:"கடவுச்சொல்லை உறுதிப்படுத்தவும்",
    full_name:"முழு பெயர்", remember_me:"என்னை நினைவில் வை",
    login_btn:"உள்நுழை", register_btn:"கணக்கை உருவாக்கவும்",
    no_account:"கணக்கு இல்லையா?", register_link:"இங்கே பதிவு செய்யுங்கள்",
    login_sub:"தனிப்பயனாக்கப்பட்ட திட்ட பரிந்துரைகளை அணுக உள்நுழையுங்கள்",
    register_sub:"SchemeNavigator-ல் சேரவும்",
    google_signin:"Google மூலம் தொடரவும்", or_email:"அல்லது மின்னஞ்சலில் உள்நுழைக",
    chat_placeholder:"எந்த திட்டத்தைப் பற்றியும் கேளுங்கள்...",
    chat_thinking:"யோசிக்கிறேன்...", chat_listening:"கேட்கிறேன்...", chat_online:"ஆன்லைன் · பன்மொழி",
    wizard_title:"விண்ணப்ப வழிகாட்டி", wizard_redirect:"அதிகாரப்பூர்வ போர்டலுக்கு செல்லுங்கள் →",
    footer_desc:"அரசாங்க திட்டங்களை கண்டறிந்து விண்ணப்பிக்க AI போர்டல்",
    quick_links:"விரைவு இணைப்புகள்", helplines_footer:"உதவி எண்கள்",
  },

  hi: {
    app_name:"SchemeConnect",
    topbar_title:"भारत सरकार | आधिकारिक योजना नेविगेटर पोर्टल",
    logo_sub:"AI-संचालित योजना सहायक",
    nav_dashboard:"डैशबोर्ड", nav_schemes:"सभी योजनाएं", nav_students:"छात्र",
    nav_all_schemes_link:"सभी योजनाएं",
    nav_all_scholarships:"सभी छात्रवृत्तियां", nav_my_profile:"मेरी प्रोफाइल",
    nav_saved:"सहेजी गई योजनाएं", nav_applications:"मेरे आवेदन",
    nav_logout:"लॉगआउट", nav_login:"लॉग इन", nav_register:"रजिस्टर करें",
    nav_search:"खोजें",
    search_bar_placeholder:"योजनाएं खोजें — नाम, श्रेणी या कीवर्ड लिखें...",
    dashboard_hello:"नमस्ते", dashboard_sub:"आपके लिए AI-मिलान की गई सरकारी योजना सिफारिशें",
    stat_matched:"मिलान की गई योजनाएं", stat_saved:"सहेजा गया",
    stat_applied:"आवेदन", stat_categories:"शीर्ष श्रेणियां",
    your_schemes:"आपकी व्यक्तिगत योजनाएं", view_apply:"देखें और आवेदन करें",
    complete_profile:"व्यक्तिगत परिणामों के लिए प्रोफाइल पूरी करें →",
    no_schemes_title:"अभी कोई योजना मेल नहीं खाती",
    no_schemes_desc:"अपनी प्रोफाइल पूरी करें ताकि ML मॉडल सर्वश्रेष्ठ योजनाएं खोज सके।",
    go_to_profile:"प्रोफाइल अपडेट करें",
    landing_title:"अपने लिए बनाई गई सरकारी योजनाएं खोजें",
    landing_desc:"हमारा ML मॉडल आपकी प्रोफाइल का विश्लेषण करके 500+ योजनाओं से मिलान करता है।",
    get_started:"मुफ़्त शुरू करें", browse_schemes:"सभी योजनाएं देखें", how_it_works:"यह कैसे काम करता है",
    all_schemes_title:"सभी सरकारी योजनाएं",
    all_schemes_sub:"सभी श्रेणियों में केंद्र और राज्य सरकारी योजनाएं देखें",
    scheme_search_placeholder:"योजनाएं खोजें...",
    view_details:"विवरण देखें →", view_details_short:"विवरण →",
    save_scheme:"योजना सहेजें", apply_now:"अभी आवेदन करें",
    eligibility:"मुख्य पात्रता:", benefits:"लाभ", documents:"आवश्यक दस्तावेज़",
    how_to_apply:"आवेदन कैसे करें", apply_wizard:"आवेदन मार्गदर्शिका",
    match_word:"मेल", hero_schemes_word:"योजनाएं", schemes_word:"योजनाएं", showing:"दिखाई जा रही हैं",
    stat_available_schemes:"उपलब्ध योजनाएं", stat_coverage:"कवरेज", stat_free:"मुफ्त", stat_application:"आवेदन",
    results_for:"खोज परिणाम", clear_filter:"हटाएं",
    sidebar_categories:"श्रेणियां", personalised_matches:"व्यक्तिगत मेल पाएं",
    login_for_ml:"लॉगिन करें और प्रोफाइल पूरी करें ताकि ML मिलान वाली योजनाएं देखें.",
    login_free:"मुफ्त लॉगिन →",
    no_schemes_clear:"अलग खोज शब्द आज़माएं या फ़िल्टर हटाएं.",
    chatbot_page_title:"SchemeConnect AI सहायक",
    chatbot_page_sub:"किसी भी भाषा में पूछें — हिंदी, तमिल, तेलुगु या अंग्रेज़ी",
    cat_all:"सभी", cat_health:"स्वास्थ्य", cat_housing:"आवास", cat_agriculture:"कृषि",
    cat_finance:"वित्त", cat_social:"सामाजिक कल्याण", cat_education:"शिक्षा",
    helplines:"हेल्पलाइन", official_links:"आधिकारिक पोर्टल",
    showing_schemes:"दिखाए जा रहे हैं", schemes_found:"योजनाएं",
    profile_title:"मेरी प्रोफाइल",
    profile_sub:"आपकी प्रोफाइल ML मॉडल द्वारा मिलान करने वाली योजनाएं खोजने के लिए उपयोग की जाती है",
    personal_details:"व्यक्तिगत विवरण", socio_economic:"सामाजिक-आर्थिक विवरण", additional_flags:"अतिरिक्त विवरण",
    age:"आयु", gender:"लिंग", state:"राज्य", district:"जिला",
    annual_income:"वार्षिक आय (₹)", occupation:"व्यवसाय", category:"सामाजिक श्रेणी",
    is_student:"वर्तमान में छात्र", is_bpl:"BPL कार्ड धारक",
    is_disabled:"दिव्यांग व्यक्ति (PwD)", is_widow:"विधवा / एकल माँ", is_urban:"शहरी निवासी",
    save_analyse:"सहेजें और पात्रता विश्लेषण करें", cancel:"रद्द करें",
    student_title:"छात्र शिक्षा योजनाएं",
    student_sub:"भारत भर के छात्रों के लिए छात्रवृत्ति, फैलोशिप और वित्तीय सहायता",
    all_scholarships:"सभी छात्रवृत्तियां", central_govt:"केंद्र सरकार", merit_based:"मेरिट आधारित",
    sc_st_obc:"SC/ST/OBC", key_deadlines:"मुख्य अंतिम तिथियां", official_portals:"आधिकारिक पोर्टल",
    doc_checklist:"दस्तावेज़ सूची", nsp_portal_open:"NSP पोर्टल खुला है",
    get_matched:"मिलान की गई छात्रवृत्तियां पाएं", login_free:"मुफ्त लॉगिन →",
    ready_to_apply:"आवेदन के लिए तैयार?", track_application:"📌 मेरा आवेदन ट्रैक करें",
    login_to_track:"ट्रैक करने के लिए लॉगिन करें",
    ask_ai_desc:"प्रश्न हैं? बहुभाषी AI चैटबॉट से पूछें।",
    email:"ईमेल पता", password:"पासवर्ड", confirm_password:"पासवर्ड की पुष्टि करें",
    full_name:"पूरा नाम", remember_me:"मुझे याद रखें",
    login_btn:"लॉग इन करें", register_btn:"खाता बनाएं",
    no_account:"खाता नहीं है?", register_link:"यहाँ रजिस्टर करें",
    login_sub:"व्यक्तिगत योजना सिफारिशें देखने के लिए लॉगिन करें",
    register_sub:"SchemeNavigator से जुड़ें",
    google_signin:"Google से जारी रखें", or_email:"या ईमेल से साइन इन करें",
    chat_placeholder:"किसी भी योजना के बारे में पूछें...",
    chat_thinking:"सोच रहा हूं...", chat_listening:"सुन रहा हूं...", chat_online:"ऑनलाइन · बहुभाषी",
    wizard_title:"आवेदन मार्गदर्शिका", wizard_redirect:"आधिकारिक पोर्टल पर जाएं →",
    footer_desc:"सरकारी योजनाओं की खोज और आवेदन के लिए AI-संचालित पोर्टल",
    quick_links:"त्वरित लिंक", helplines_footer:"हेल्पलाइन",
  },

  te: {
    app_name:"SchemeConnect",
    topbar_title:"భారత ప్రభుత్వం | అధికారిక పథకం నావిగేటర్ పోర్టల్",
    logo_sub:"AI-ఆధారిత పథకం సహాయకుడు",
    nav_dashboard:"డాష్‌బోర్డ్", nav_schemes:"అన్ని పథకాలు", nav_students:"విద్యార్థులు",
    nav_all_schemes_link:"అన్ని పథకాలు",
    nav_all_scholarships:"అన్ని స్కాలర్‌షిప్‌లు", nav_my_profile:"నా ప్రొఫైల్",
    nav_saved:"సేవ్ చేసిన పథకాలు", nav_applications:"నా దరఖాస్తులు",
    nav_logout:"లాగ్ అవుట్", nav_login:"లాగిన్", nav_register:"నమోదు",
    nav_search:"వెతకండి",
    search_bar_placeholder:"పథకాలు వెతకండి — పేరు, వర్గం లేదా కీవర్డ్...",
    dashboard_hello:"నమస్కారం", dashboard_sub:"మీ కోసం AI-సరిపోలిక ప్రభుత్వ పథకం సిఫార్సులు",
    stat_matched:"సరిపోలిన పథకాలు", stat_saved:"సేవ్ చేసినవి",
    stat_applied:"దరఖాస్తులు", stat_categories:"ముఖ్య వర్గాలు",
    your_schemes:"మీ వ్యక్తిగత పథకాలు", view_apply:"చూడండి & దరఖాస్తు చేయండి",
    complete_profile:"వ్యక్తిగత ఫలితాల కోసం ప్రొఫైల్ పూర్తి చేయండి →",
    no_schemes_title:"ఇంకా పథకాలు సరిపోలలేదు",
    no_schemes_desc:"మీ ప్రొఫైల్ పూర్తి చేయండి, ML మోడల్ ఉత్తమ పథకాలు కనుగొంటుంది.",
    go_to_profile:"ప్రొఫైల్ నవీకరించండి",
    landing_title:"మీ కోసం రూపొందించిన ప్రభుత్వ పథకాలను కనుగొనండి",
    landing_desc:"మా ML మోడల్ మీ ప్రొఫైల్‌ను విశ్లేషించి 500+ పథకాలతో సరిపోల్చుతుంది.",
    get_started:"ఉచితంగా ప్రారంభించండి", browse_schemes:"అన్ని పథకాలు చూడండి", how_it_works:"ఇది ఎలా పని చేస్తుంది",
    all_schemes_title:"అన్ని ప్రభుత్వ పథకాలు",
    all_schemes_sub:"అన్ని వర్గాలలో కేంద్ర మరియు రాష్ట్ర ప్రభుత్వ పథకాలు చూడండి",
    scheme_search_placeholder:"పథకాలు వెతకండి...",
    view_details:"వివరాలు చూడండి →", view_details_short:"వివరాలు →",
    save_scheme:"పథకాన్ని సేవ్ చేయండి", apply_now:"ఇప్పుడే దరఖాస్తు చేయండి",
    eligibility:"ముఖ్య అర్హత:", benefits:"ప్రయోజనాలు", documents:"అవసరమైన పత్రాలు",
    how_to_apply:"దరఖాస్తు ఈలు చేయాలి", apply_wizard:"దరఖాస్తు మార్గదర్శి",
    match_word:"సరిపోలికె", hero_schemes_word:"పథకాలు", schemes_word:"పథకాలు", showing:"చూపిస్తున్నాము",
    stat_available_schemes:"అందుబాటులో ఉన్న పథకాలు", stat_coverage:"వ్యాప్తి", stat_free:"ఉచితం", stat_application:"దరఖాస్తు",
    results_for:"వెతుకులు", clear_filter:"తొలగించండి",
    sidebar_categories:"వర్గాలు", personalised_matches:"వ్యక్తిగత సరిపోలికలు పొందండి",
    login_for_ml:"లాగిన్ చేసి ప్రొఫైల్ పూర్తి చేసి ML సరిపోలిక పథకాలు చూడండి.",
    login_free:"ఉచిత లాగిన్ →",
    no_schemes_clear:"వేరు వెతుకు పదం ప్రయత్నించండి లేదా ఫిల్టర్ తొలగించండి.",
    chatbot_page_title:"SchemeConnect AI సహాయకుడు",
    chatbot_page_sub:"ఏదైనా భాషలో అడగండి — తెలుగు, హిందీ, తమిళ్ లేదా ఇంగ్లీషు",
    cat_all:"అన్నీ", cat_health:"ఆరోగ్యం", cat_housing:"గృహ నిర్మాణం", cat_agriculture:"వ్యవసాయం",
    cat_finance:"ఆర్థికం", cat_social:"సమాజ సంక్షేమం", cat_education:"విద్య",
    helplines:"హెల్ప్‌లైన్లు", official_links:"అధికారిక పోర్టల్‌లు",
    showing_schemes:"చూపిస్తున్నాము", schemes_found:"పథకాలు",
    profile_title:"నా ప్రొఫైల్",
    profile_sub:"మీ ప్రొఫైల్ ML మోడల్ ద్వారా పథకాలను సరిపోల్చడానికి ఉపయోగించబడుతుంది",
    personal_details:"వ్యక్తిగత వివరాలు", socio_economic:"సామాజిక-ఆర్థిక వివరాలు", additional_flags:"అదనపు వివరాలు",
    age:"వయస్సు", gender:"లింగం", state:"రాష్ట్రం", district:"జిల్లా",
    annual_income:"వార్షిక ఆదాయం (₹)", occupation:"వృత్తి", category:"సామాజిక వర్గం",
    is_student:"ప్రస్తుతం విద్యార్థి", is_bpl:"BPL కార్డు హోల్డర్",
    is_disabled:"వికలాంగుడు (PwD)", is_widow:"వితంతువు / ఒంటరి తల్లి", is_urban:"పట్టణ నివాసి",
    save_analyse:"సేవ్ చేయండి & అర్హత విశ్లేషించండి", cancel:"రద్దు చేయండి",
    student_title:"విద్యార్థి విద్య పథకాలు",
    student_sub:"భారతదేశం అంతటా విద్యార్థులకు స్కాలర్‌షిప్‌లు మరియు ఆర్థిక సహాయం",
    all_scholarships:"అన్ని స్కాలర్‌షిప్‌లు", central_govt:"కేంద్ర ప్రభుత్వం", merit_based:"మెరిట్ ఆధారిత",
    sc_st_obc:"SC/ST/OBC", key_deadlines:"ముఖ్యమైన గడువులు", official_portals:"అధికారిక పోర్టల్‌లు",
    doc_checklist:"పత్రాల జాబితా", nsp_portal_open:"NSP పోర్టల్ తెరవబడింది",
    get_matched:"సరిపోలిన స్కాలర్‌షిప్‌లు పొందండి", login_free:"ఉచిత లాగిన్ →",
    ready_to_apply:"దరఖాస్తు చేయడానికి సిద్ధంగా ఉన్నారా?", track_application:"📌 నా దరఖాస్తు ట్రాక్ చేయండి",
    login_to_track:"ట్రాక్ చేయడానికి లాగిన్ చేయండి",
    ask_ai_desc:"ప్రశ్నలు ఉన్నాయా? బహుభాషా AI చాట్‌బాట్‌ని అడగండి.",
    email:"ఇమెయిల్ చిరునామా", password:"పాస్‌వర్డ్", confirm_password:"పాస్‌వర్డ్ నిర్ధారించండి",
    full_name:"పూర్తి పేరు", remember_me:"నన్ను గుర్తుంచుకో",
    login_btn:"లాగిన్ చేయండి", register_btn:"ఖాతా సృష్టించండి",
    no_account:"ఖాతా లేదా?", register_link:"ఇక్కడ నమోదు చేయండి",
    login_sub:"వ్యక్తిగత పథకం సిఫార్సులు యాక్సెస్ చేయడానికి లాగిన్ చేయండి",
    register_sub:"SchemeNavigator లో చేరండి",
    google_signin:"Google తో కొనసాగించండి", or_email:"లేదా ఇమెయిల్‌తో సైన్ ఇన్ చేయండి",
    chat_placeholder:"ఏదైనా పథకం గురించి అడగండి...",
    chat_thinking:"ఆలోచిస్తున్నాను...", chat_listening:"వింటున్నాను...", chat_online:"ఆన్‌లైన్ · బహుభాషా",
    wizard_title:"దరఖాస్తు మార్గదర్శి", wizard_redirect:"అధికారిక పోర్టల్‌కు వెళ్ళండి →",
    footer_desc:"ప్రభుత్వ పథకాలను కనుగొని దరఖాస్తు చేయడానికి AI పోర్టల్",
    quick_links:"త్వరిత లింక్‌లు", helplines_footer:"హెల్ప్‌లైన్లు",
  },
};

let currentLang = document.cookie.match(/lang=([a-z]{2})/)?.[1] || 'en';

// Map of English text -> i18n key (for server-rendered content without data-i18n)
const TEXT_MAP_EN = {
  // Category badges / tab labels
  'HEALTH':'cat_health','HOUSING':'cat_housing','AGRICULTURE':'cat_agriculture',
  'FINANCE':'cat_finance','SOCIAL':'cat_social','EDUCATION':'cat_education',
  'Health':'cat_health','Housing':'cat_housing','Agriculture':'cat_agriculture',
  'Finance':'cat_finance','Social Welfare':'cat_social','Education':'cat_education',
  'All':'cat_all',
  // Card labels
  'Key Eligibility:':'eligibility',
  'How to Apply':'how_to_apply',
  'Details →':'view_details_short',
  'View Details →':'view_details',
  'Match':'match_word',
  'Showing':'showing',
  'Available Schemes':'stat_available_schemes',
  'Coverage':'stat_coverage',
  'Free':'stat_free',
  'Application':'stat_application',
  'Schemes':'hero_schemes_word',
  'Results for':'results_for',
  'Clear':'clear_filter',
  'Categories':'sidebar_categories',
  'Get Personalised Matches':'personalised_matches',
  'Login Free →':'login_free',
  'Official Portals':'official_links',
  'Helplines':'helplines_footer',
  // Scheme buttons
  'Apply Now':'apply_now',
  'Save Scheme':'save_scheme',
  'Application Guide':'apply_wizard',
  // Student page
  'All Scholarships':'nav_all_scholarships',
  'Central Govt':'central_govt',
  'Merit-Based':'merit_based',
  'SC/ST/OBC':'sc_st_obc',
  // Search
  'Search':'nav_search',
  // Footer
  'Quick Links':'quick_links',
};

function applyTranslations(lang) {
  const dict = I18N[lang] || I18N.en;

  // 1. Translate [data-i18n] text content
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.getAttribute('data-i18n');
    if (dict[key] !== undefined) el.textContent = dict[key];
  });

  // 2. Translate placeholders [data-i18n-ph]
  document.querySelectorAll('[data-i18n-ph]').forEach(el => {
    const key = el.getAttribute('data-i18n-ph');
    if (dict[key] !== undefined) el.placeholder = dict[key];
  });

  // 3. Translate aria-labels [data-i18n-aria]
  document.querySelectorAll('[data-i18n-aria]').forEach(el => {
    const key = el.getAttribute('data-i18n-aria');
    if (dict[key] !== undefined) el.setAttribute('aria-label', dict[key]);
  });

  // 4. Translate server-rendered text nodes using TEXT_MAP_EN
  //    (handles dynamic scheme cards, category badges, buttons etc.)
  if (lang !== 'en') {
    _translateByTextMap(dict);
  } else {
    _translateByTextMap(I18N.en);  // restore English originals
  }

  // 5. Update chat inputs
  const chatInput = document.getElementById('chatInput');
  if (chatInput && dict.chat_placeholder) chatInput.placeholder = dict.chat_placeholder;
  const pageInput = document.getElementById('pageInput');
  if (pageInput && dict.chat_placeholder) pageInput.placeholder = dict.chat_placeholder;

  // 6. Update document language
  document.documentElement.lang = lang;
  currentLang = lang;
  document.cookie = `lang=${lang};path=/;max-age=86400`;
}

function _translateByTextMap(dict) {
  const map = TEXT_MAP_EN;
  // Walk all leaf text elements that are likely to contain static English labels
  const selectors = [
    '.psc-badge','.psc-eligibility strong','.psc-btn',
    '.apply-guide-btn','.cat-tab-link span',
    '.cat-quick-link span','.cat-sidebar-card h4',
    '.psc-match','button[class*="btn"]',
    '.chs-lbl','.cat-result-count span',
    '.badge-health,.badge-housing,.badge-agriculture,.badge-finance,.badge-social,.badge-education',
    'button.psc-btn','a.psc-btn'
  ];
  selectors.forEach(sel => {
    document.querySelectorAll(sel).forEach(el => {
      if (el.getAttribute('data-i18n')) return; // already handled
      if (el.children.length > 0) return; // not a leaf
      const orig = el.textContent.trim();
      if (map[orig]) {
        const key = map[orig];
        if (dict[key]) el.textContent = dict[key];
      }
    });
  });

  // Also translate specific text-content within buttons that have mixed emoji+text
  document.querySelectorAll('.apply-guide-btn, .psc-btn, a.psc-btn').forEach(btn => {
    btn.childNodes.forEach(node => {
      if (node.nodeType === 3) { // text node
        const trimmed = node.textContent.trim();
        if (map[trimmed] && dict[map[trimmed]]) {
          node.textContent = ' ' + dict[map[trimmed]];
        }
      }
    });
  });
}

function switchLang(lang) {
  applyTranslations(lang);
  // Sync chatbot language selector
  const sel = document.getElementById('chatLangSel');
  if (sel) sel.value = lang;
  // Dispatch event so other scripts can react
  document.dispatchEvent(new CustomEvent('langChanged', { detail: { lang } }));
}

document.addEventListener('DOMContentLoaded', () => applyTranslations(currentLang));