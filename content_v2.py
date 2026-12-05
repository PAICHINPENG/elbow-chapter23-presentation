"""Shared, source-labelled copy for the web report and editable slide deck."""

BOOK = "Supplied Sports Health textbook, Chapter 23: The Elbow (printed pp. 645–663)"
HOPKINS_CUBITAL = "https://www.hopkinsmedicine.org/health/conditions-and-diseases/cubital-tunnel-syndrome"
HOPKINS_UCL = "https://www.hopkinsmedicine.org/health/conditions-and-diseases/ulnar-collateral-ligament-ucl-injuries-of-the-elbow"
HOPKINS_TJ = "https://www.hopkinsmedicine.org/health/treatment-tests-and-therapies/tommy-john-surgery-ulnar-collateral-ligament-reconstruction"

SECTIONS = [
    dict(id="overview", chapter="01 / Foundations", title="The elbow: a working overview", zh="手肘概論", source="Book · pp. 645–646", points=[
        "The elbow links the humerus（肱骨） to the radius（橈骨） and ulna（尺骨）.",
        "It positions the hand through flexion（屈曲）, extension（伸展）, pronation（旋前） and supination（旋後）.",
        "History, mechanism and pain location guide the examination; one finding alone does not establish a diagnosis."],
        detail="Chapter 23 begins with anatomy and then moves from assessment to injury recognition and rehabilitation. This report follows that order. The final section clearly separates two modern clinical supplements from the supplied book."),
    dict(id="anatomy", chapter="01 / Foundations", title="Bones, joints and stabilizers", zh="骨骼、關節與穩定構造", source="Book · pp. 645–647", points=[
        "The humeroulnar joint（肱尺關節） supplies much of the hinge motion; the radial head（橈骨頭） participates in forearm rotation.",
        "The olecranon（鷹嘴） is the posterior bony point; the medial and lateral epicondyles（內、外側上髁） anchor forearm muscle groups.",
        "The ulnar collateral ligament, UCL（尺側副韌帶）, resists valgus load（外翻負荷） on the inner elbow.",
        "The ulnar nerve（尺神經） passes close to the inner elbow and can produce symptoms in the ring and little fingers."],
        detail="These landmarks help explain why a precise pain map matters. Medial pain may involve a ligament, flexor tendon origin or nerve; lateral pain often points toward the extensor tendon origin. The same movement can stress several structures."),
    dict(id="mechanisms", chapter="01 / Foundations", title="Two common injury mechanisms", zh="兩種常見受傷機轉", source="Book · pp. 645, 652–657", points=[
        "Repeated throwing（重複投擲） exposes the medial elbow to valgus stress（外翻應力） and may create gradual overload.",
        "A fall on an outstretched hand（手掌撐地跌倒） can drive hyperextension（過度伸展） and produce a sprain, fracture or dislocation.",
        "A direct blow can cause a contusion（挫傷） or irritate the olecranon bursa（鷹嘴滑囊）.",
        "Ask whether symptoms began suddenly, after one event, or gradually with training volume."],
        detail="The mechanism narrows the differential but does not replace examination. For example, a thrower with medial pain needs assessment of stability and nerve symptoms, whereas visible deformity after a fall requires urgent medical evaluation."),
    dict(id="history", chapter="02 / Assessment", title="History and observation", zh="病史與視診", source="Book · pp. 647–649", points=[
        "Record the activity, onset, mechanism, exact pain site, prior episodes and change in performance.",
        "Compare both elbows for swelling（腫脹）, bruising（瘀青）, deformity（變形） and carrying angle（提攜角）.",
        "Watch active movement; do not force a painful or visibly deformed elbow through its range.",
        "Ask about numbness, tingling and hand weakness as well as pain."],
        detail="A brief, structured history often identifies whether the problem is traumatic or related to repeated load. Observation starts before special tests: a person protecting the arm or losing normal motion may need a different pathway from someone with isolated tenderness."),
    dict(id="palpation", chapter="02 / Assessment", title="Palpation and movement", zh="觸診與活動測試", source="Book · pp. 649–650", points=[
        "Palpate the medial and lateral epicondyles（內、外側上髁）, olecranon（鷹嘴） and radial head（橈骨頭）.",
        "Check flexion / extension（屈曲／伸展） and pronation / supination（旋前／旋後） against the other side.",
        "Use gentle resisted wrist movements to help localize the flexor or extensor tendon origin.",
        "Document where pain occurs and whether motion is limited by pain, stiffness or a mechanical block."],
        detail="Palpation should be systematic rather than focused only on the spot a person points to. Pain with resisted wrist extension can support a lateral tendon origin problem; resisted wrist flexion may support a medial one. These are clues, not stand-alone diagnoses."),
    dict(id="special-tests", chapter="02 / Assessment", title="Special tests and neurovascular checks", zh="特殊測試與神經血管檢查", source="Book · pp. 650–651", points=[
        "Valgus stress testing（外翻壓力測試） examines medial stability and may provoke pain near the UCL（尺側副韌帶）.",
        "Tinel sign（廷內氏徵象） over the ulnar nerve（尺神經） may reproduce tingling toward the ring and little fingers.",
        "Check distal pulse（遠端脈搏）, skin color, sensation（感覺） and hand movement after a significant injury.",
        "Interpret tests alongside the mechanism, palpation and full examination."],
        detail="Special tests are most useful when the suspected structure is already clear from the history. A positive response may have more than one explanation. New sensory loss, weakness or reduced circulation after trauma changes the priority to urgent assessment."),
    dict(id="red-flags", chapter="02 / Assessment", title="When the examination must stop", zh="需要立即轉介的警訊", source="Book · pp. 647–651, 656–657", points=[
        "Visible deformity, severe pain or rapid swelling after trauma raises concern for fracture（骨折） or dislocation（脫臼）.",
        "Numbness, increasing weakness, or a weak / absent distal pulse（遠端脈搏） requires urgent medical review.",
        "Protect and immobilize（固定） the limb in a comfortable position; reassess circulation and sensation.",
        "Do not attempt to reduce（復位） a suspected dislocation in a classroom or field setting."],
        detail="The goal of initial care is to prevent additional damage while arranging appropriate medical evaluation. A normal-looking hand does not rule out a serious elbow injury, so repeat neurovascular checks when symptoms change."),
    dict(id="acute", chapter="03 / Injury patterns", title="Contusion, bursitis, strain and sprain", zh="挫傷、滑囊炎、拉傷與扭傷", source="Book · pp. 651–653", points=[
        "Contusion（挫傷） follows a blow and may cause focal pain and swelling.",
        "Olecranon bursitis（鷹嘴滑囊炎） presents as swelling over the point of the elbow.",
        "Muscle strain（肌肉拉傷） causes pain with contraction or stretch of the involved muscle.",
        "Ligament sprain（韌帶扭傷） may follow hyperextension or valgus force and can impair stability."],
        detail="These conditions differ by injured tissue even when symptoms overlap. The book discusses immediate protection and symptom control, followed by reassessment and progressive rehabilitation. Marked functional loss or suspected bony injury should be referred rather than treated as a simple strain."),
    dict(id="tennis-elbow", chapter="03 / Injury patterns", title="Tennis elbow: lateral epicondylitis", zh="網球肘：外側上髁炎", source="Book · pp. 653–654", points=[
        "The textbook explicitly names lateral epicondylitis（外側上髁炎） as tennis elbow（網球肘）.",
        "Repeated wrist and forearm loading can irritate the extensor tendon origin（伸腕肌腱附著處） near the lateral epicondyle（外側上髁）.",
        "Typical findings include lateral aching and tenderness, with pain on resisted wrist extension（抗阻腕伸）.",
        "The book emphasizes modifying aggravating load and then restoring flexibility and strength gradually."],
        detail="Despite the name, tennis is only one possible activity. The book also lists other sports with repeated forearm motion. The examination should distinguish this pattern from ligament, joint or nerve problems when symptoms are atypical."),
    dict(id="medial-elbow", chapter="03 / Injury patterns", title="Medial epicondylitis and UCL sprain", zh="內側上髁炎與尺側副韌帶扭傷", source="Book · pp. 652–654", points=[
        "Medial epicondylitis（內側上髁炎） involves the flexor-pronator tendon origin（屈腕旋前肌腱起點） and may hurt with resisted wrist flexion（抗阻腕屈）.",
        "A UCL sprain（尺側副韌帶扭傷） is a different tissue injury associated with valgus load（外翻負荷）.",
        "Both may cause inner-elbow pain, so tenderness location, throwing history and stability findings matter.",
        "Do not label all medial pain in a thrower as the same diagnosis."],
        detail="This distinction matters when discussing Tommy John surgery later: that operation reconstructs the UCL, not the flexor tendon origin. The textbook describes medial ligament sprains and chronic medial epicondylitis as separate injury patterns."),
    dict(id="youth", chapter="03 / Injury patterns", title="The young throwing athlete", zh="青少年投擲運動員", source="Book · pp. 655–656", points=[
        "Little League elbow（少棒肘） refers to medial elbow overload around immature growth structures（未成熟生長構造）.",
        "Pain that persists during or after throwing is a reason to stop throwing and seek assessment.",
        "Osteochondritis dissecans, OCD（剝離性骨軟骨炎）, is a separate joint-surface condition that can limit motion or cause catching.",
        "Growth stage changes the likely injured tissue and the return-to-sport plan."],
        detail="Children are not simply smaller adults. The book separates juvenile overuse patterns from adult ligament and tendon problems. Persistent pain, swelling, loss of extension or mechanical symptoms deserve clinical evaluation."),
    dict(id="trauma", chapter="03 / Injury patterns", title="Fracture and dislocation", zh="骨折與脫臼", source="Book · pp. 656–659", points=[
        "Falls and high force events can cause fracture（骨折） or elbow dislocation（肘關節脫臼）.",
        "Look for deformity, marked swelling, severe pain and an inability to move or use the arm.",
        "Check hand sensation and circulation before and after immobilization（固定）.",
        "Prompt medical assessment is essential because associated nerve or vessel injury can occur."],
        detail="The textbook includes management pathways for posterior elbow dislocation and fracture. For a classroom presentation, the key field principle is recognition and safe referral, not performing a reduction. Recovery depends on the injury and medical treatment."),
    dict(id="rehab", chapter="04 / Recovery", title="Rehabilitation is progressive", zh="循序漸進的復健", source="Book · pp. 659–662", points=[
        "Protect healing tissue and control symptoms before increasing load.",
        "Restore range of motion, ROM（關節活動度）, without forcing painful movement.",
        "Rebuild strength（肌力）, stability（穩定性） and coordination（協調） with graded tasks.",
        "Advance to sport-specific drills（專項訓練） only when symptoms and movement quality permit."],
        detail="The book organizes rehabilitation around mobility, strengthening and functional progression. A single timeline does not suit every diagnosis. An athlete recovering from a fracture or instability needs the treating clinician's restrictions integrated into the plan."),
    dict(id="return", chapter="04 / Recovery", title="Return to sport: demonstrate readiness", zh="重返運動的準備度", source="Book · pp. 660–663", points=[
        "Check sport-appropriate motion, strength and control compared with the uninjured side.",
        "Complete a graded progression from basic movement to sport tasks without symptom flare.",
        "Confirm joint stability and normal neurovascular（神經血管） findings when relevant.",
        "Use medical clearance（醫療許可） for significant injury or surgery; do not rely on time alone."],
        detail="The textbook uses functional progression and discusses strength targets before demanding activity. In practice, criteria depend on the injury and sport. This slide is a study framework rather than an individual clearance decision."),
    dict(id="review", chapter="04 / Recovery", title="Chapter 23: four takeaways", zh="第 23 章四個重點", source="Book · pp. 645–663", points=[
        "Name the bones and movements before interpreting symptoms.",
        "Use mechanism, location and examination together rather than relying on one test.",
        "Separate tendon, ligament, nerve, growth-plate and bone problems.",
        "Protect urgent injuries; progress rehabilitation by function and symptoms."],
        detail="Tennis elbow belongs to the original textbook section on lateral epicondylitis. The next two topics are added clinical context and are deliberately placed after this chapter review."),
    dict(id="cubital", chapter="05 / Supplement", title="Cubital tunnel syndrome", zh="肘隧道症候群", source="Supplement · Johns Hopkins Medicine", url=HOPKINS_CUBITAL, points=[
        "The ulnar nerve（尺神經） can be irritated or compressed at the inner elbow（手肘內側）.",
        "Numbness or tingling（麻木或刺麻） usually affects the ring and little fingers（無名指與小指）, often with prolonged elbow flexion（屈曲）.",
        "Weak grip（握力下降） or clumsiness（手部笨拙） needs clinical assessment.",
        "Reducing prolonged pressure on the elbow and changing position may help; persistent symptoms warrant evaluation."],
        detail="This is a nerve problem, not the same condition as medial epicondylitis or a UCL injury. For people who work at a desk, sustained elbow flexion or leaning on a hard edge can aggravate symptoms. Diagnosis may include a clinical examination and, when indicated, nerve testing."),
    dict(id="tommy-john", chapter="05 / Supplement", title="Tommy John surgery", zh="尺側副韌帶重建術", source="Supplement · Johns Hopkins Medicine", url=HOPKINS_TJ, points=[
        "Tommy John surgery reconstructs a damaged ulnar collateral ligament, UCL（尺側副韌帶）, on the inner elbow.",
        "A tendon graft（肌腱移植物） is secured between the humerus（肱骨） and ulna（尺骨） to replace the injured ligament.",
        "It is considered for selected patients with persistent pain or instability and high throwing demands, not for every UCL tear.",
        "Rehabilitation is lengthy; competitive throwing commonly takes about 9–12 months or longer to return."],
        detail="The operation addresses a ligament injury rather than tennis elbow. Nonoperative treatment may be appropriate for some UCL injuries. Surgical technique and return timing depend on the tear, athlete and treating team; gradual loading of the graft is essential."),
]

