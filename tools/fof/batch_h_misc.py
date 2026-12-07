from rounds import R
D, A, GM, PS, WH, OE, BS, ET, GE = ("Dermatology", "Allergy & Immunology", "General Medicine", "Psychiatry",
    "Women's Health", "Ophthalmology & ENT", "Biostatistics", "Ethics", "Geriatrics")

# ---------------- Dermatology ----------------
R(D, "Psoriasis can appear at sites of skin injury (Koebner phenomenon).",
  "Also seen in lichen planus and vitiligo.",
  "Lithium and beta-blockers can worsen psoriasis.",
  "So can antimalarials.",
  "Systemic glucocorticoids are a preferred treatment for widespread psoriasis.",
  "Stopping systemic steroids can trigger a severe pustular flare. They are generally avoided.")

R(D, "Seborrheic dermatitis is more common in Parkinson disease and HIV.",
  "Often severe in HIV.",
  "Ketoconazole shampoo treats seborrheic dermatitis.",
  "Targets Malassezia yeast.",
  "Seborrheic dermatitis is caused by Staphylococcus aureus colonization.",
  "Malassezia yeast is implicated.")

R(D, "Basal cell carcinoma rarely metastasizes.",
  "Locally destructive.",
  "Squamous cell carcinoma is the most common skin cancer in organ transplant recipients.",
  "Much more aggressive.",
  "Basal cell carcinoma is the most common skin cancer in organ transplant recipients.",
  "SCC outnumbers BCC in transplant recipients, the reverse of the general population.")

R(D, "Merkel cell carcinoma is linked to Merkel cell polyomavirus.",
  "Aggressive neuroendocrine skin cancer.",
  "Actinic keratoses can progress to squamous cell carcinoma.",
  "Sun-damaged skin.",
  "Kaposi sarcoma is caused by Epstein-Barr virus.",
  "Kaposi sarcoma is caused by HHV-8.")

R(D, "Bullous pemphigoid causes tense blisters, mostly in older adults.",
  "Antibodies to the basement membrane.",
  "Pemphigus vulgaris usually involves the mouth.",
  "Often first.",
  "Bullous pemphigoid usually involves the mouth with fragile, flaccid blisters.",
  "That describes pemphigus vulgaris. Pemphigoid causes tense blisters and rarely involves the mouth.")

R(D, "Recurrent erythema multiforme is often triggered by herpes simplex.",
  "Suppressive antivirals help.",
  "Erythema multiforme causes target lesions.",
  "Three zones.",
  "Erythema multiforme lesions are typically centered on the trunk.",
  "EM favors the hands, feet and extremities. Trunk-centered lesions suggest SJS/TEN.")

R(D, "Terry's nails, white with a dark distal band, are seen in cirrhosis.",
  "Also heart failure and diabetes.",
  "Beau's lines are transverse grooves in the nails after a serious illness.",
  "Growth pauses.",
  "Splinter hemorrhages are specific for infective endocarditis.",
  "Splinter hemorrhages are nonspecific and are most often from minor trauma.")

R(D, "Chronic urticaria lasts more than 6 weeks.",
  "Extensive allergy testing rarely helps.",
  "Second-generation antihistamines can be increased up to four times the usual dose for chronic urticaria.",
  "Before omalizumab.",
  "Chronic spontaneous urticaria is usually caused by a food allergy.",
  "It is usually idiopathic or autoimmune. Food allergy rarely causes chronic hives.")

R(D, "Sweet syndrome can be associated with acute myeloid leukemia.",
  "Tender red plaques with fever.",
  "Sweet syndrome responds quickly to glucocorticoids.",
  "Within days.",
  "Sweet syndrome typically comes with a low neutrophil count.",
  "Sweet syndrome typically has neutrophilia and a neutrophilic skin infiltrate.")

R(D, "Vitiligo is associated with autoimmune thyroid disease.",
  "Check TSH.",
  "Lichen planus can show fine white lines called Wickham striae.",
  "Purple, polygonal papules.",
  "Lichen planus is most associated with hepatitis B.",
  "Lichen planus is most associated with hepatitis C.")

# ---------------- Allergy & Immunology ----------------
R(A, "Alpha-gal allergy to red meat is linked to lone star tick bites.",
  "Southeastern US.",
  "People with alpha-gal allergy can react to cetuximab.",
  "It carries alpha-gal.",
  "Alpha-gal allergy reactions usually start within minutes of eating red meat.",
  "They are typically delayed 3 to 6 hours.")

R(A, "Serum tryptase peaks about 1 to 2 hours after anaphylaxis begins.",
  "Draw early.",
  "A persistently high baseline tryptase can suggest mastocytosis.",
  "Above 20 ng/mL.",
  "A normal tryptase during a reaction rules out anaphylaxis.",
  "Tryptase is often normal in food-induced anaphylaxis. A normal level does not exclude it.")

R(A, "Common variable immunodeficiency has low IgG and poor responses to vaccines.",
  "Recurrent sinopulmonary infections.",
  "Selective IgA deficiency can cause anaphylaxis to blood products containing IgA.",
  "Use IgA-deficient products.",
  "Selective IgA deficiency usually causes severe recurrent infections.",
  "Most people with IgA deficiency have no symptoms.")

R(A, "Early complement deficiencies (such as C2 and C4) are linked to lupus-like disease.",
  "Poor immune complex clearance.",
  "Hereditary angioedema is caused by C1 inhibitor deficiency or dysfunction.",
  "Bradykinin-mediated.",
  "Terminal complement deficiency (C5-C9) mainly causes recurrent staphylococcal infections.",
  "Terminal complement deficiency mainly causes recurrent Neisseria infections.")

R(A, "Reactions to iodinated contrast are not caused by shellfish allergy.",
  "No cross-reactivity.",
  "Aspirin desensitization is used in aspirin-exacerbated respiratory disease.",
  "Then daily aspirin.",
  "Vancomycin flushing syndrome is an IgE-mediated allergy that rules out future vancomycin use.",
  "It is not IgE-mediated. Slow the infusion and premedicate.")

# ---------------- General medicine & geriatrics ----------------
R(GM, "USPSTF recommends osteoporosis screening for all women 65 and older.",
  "Younger women at increased risk too.",
  "USPSTF recommends hepatitis C screening for adults 18 to 79.",
  "At least once.",
  "USPSTF recommends routine osteoporosis screening for men starting at age 70.",
  "Evidence is insufficient for routine screening in men.")

R(GM, "Statins are recommended for adults 40 to 75 with a 10-year cardiovascular risk of 10% or more and a risk factor.",
  "USPSTF.",
  "Starting low-dose aspirin for primary prevention is not recommended for adults 60 and older.",
  "Bleeding outweighs benefit.",
  "Starting low-dose aspirin is recommended for primary prevention in adults over 70.",
  "In ASPREE, aspirin did not lower events in older adults and raised bleeding.")

R(GM, "Hepatitis B vaccination is recommended for all adults 19 to 59.",
  "ACIP 2022.",
  "The recombinant zoster vaccine is a 2-dose series.",
  "2 to 6 months apart.",
  "Shingrix should be avoided in adults who have already had shingles.",
  "Shingrix is recommended even after shingles, to prevent recurrence.")

R(GE, "Exercise programs reduce falls in older adults.",
  "Strength and balance.",
  "Vitamin D supplements alone do not prevent falls in community-dwelling older adults.",
  "USPSTF.",
  "Benzodiazepines lower fall risk in older adults by improving sleep.",
  "Benzodiazepines raise fall and fracture risk in older adults.")

R(GE, "A stage 3 pressure injury is full-thickness skin loss without exposed bone or tendon.",
  "Fat may be visible.",
  "Regular repositioning helps prevent pressure injuries.",
  "Plus support surfaces.",
  "A stage 1 pressure injury is an open, shallow ulcer.",
  "Stage 1 is intact skin with nonblanchable redness. An open shallow ulcer is stage 2.")

R(GE, "The MoCA is more sensitive than the MMSE for mild cognitive impairment.",
  "Tests executive function.",
  "Memantine is an NMDA receptor antagonist.",
  "For moderate to severe Alzheimer disease.",
  "Donepezil commonly causes tachycardia.",
  "Donepezil can cause bradycardia and syncope.")

R(GM, "Stopping smoking before surgery lowers wound complications.",
  "Several weeks ahead is best.",
  "The Revised Cardiac Risk Index counts a creatinine above 2 mg/dL as a risk factor.",
  "One of six factors.",
  "Elective noncardiac surgery is safe 2 weeks after a drug-eluting stent.",
  "Elective surgery is usually delayed at least 6 months (3 months if needed) after a drug-eluting stent.")

R(GM, "Most patients with atrial fibrillation on warfarin do not need heparin bridging for surgery.",
  "BRIDGE trial.",
  "Apixaban is usually stopped 1 to 2 days before surgery depending on bleeding risk.",
  "Longer with poor kidney function.",
  "In BRIDGE, heparin bridging lowered stroke in AF patients stopping warfarin for surgery.",
  "Bridging did not lower clots and caused more major bleeding.")

R(GM, "Hospice requires a prognosis of 6 months or less if the illness runs its usual course.",
  "Two physicians certify.",
  "Low-dose opioids can relieve breathlessness in advanced illness.",
  "Without hastening death at proper doses.",
  "Morphine is the preferred opioid in severe kidney failure.",
  "Morphine metabolites build up in kidney failure. Fentanyl or hydromorphone are safer.")

R(GM, "Glycopyrrolate can reduce terminal respiratory secretions ('death rattle').",
  "Repositioning too.",
  "Methylnaltrexone treats opioid-induced constipation.",
  "A peripheral opioid antagonist.",
  "Tolerance develops to opioid-induced constipation, as it does to nausea.",
  "Tolerance does not develop to constipation. Prescribe a bowel regimen with every opioid.")

R(GM, "Combining a nicotine patch with a short-acting nicotine product works better than either alone.",
  "Gum, lozenge or inhaler.",
  "Bupropion lowers the seizure threshold.",
  "Avoid with seizures or eating disorders.",
  "In EAGLES, varenicline significantly increased serious neuropsychiatric events.",
  "EAGLES found no significant increase, even in people with psychiatric illness.")

R(GM, "Symptom-triggered benzodiazepine dosing using CIWA-Ar reduces total benzodiazepine use in alcohol withdrawal.",
  "For patients who can report symptoms.",
  "Naltrexone should not be given to patients taking opioids.",
  "It precipitates withdrawal.",
  "Acamprosate is the preferred alcohol use disorder drug in severe kidney disease.",
  "Acamprosate is cleared by the kidneys and is contraindicated in severe kidney disease.")

# ---------------- Psychiatry ----------------
R(PS, "SSRIs can cause hyponatremia, especially in older adults.",
  "SIADH.",
  "Citalopram should not exceed 20 mg a day in adults over 60.",
  "QT prolongation.",
  "Bupropion commonly causes sexual dysfunction.",
  "Bupropion has a low rate of sexual side effects and is sometimes used to counter SSRI effects.")

R(PS, "Lithium has a narrow therapeutic window.",
  "Check levels often.",
  "Lithium can cause hypothyroidism.",
  "Check TSH.",
  "Lithium commonly causes hypocalcemia.",
  "Lithium can cause hypercalcemia through hyperparathyroidism.")

R(PS, "Antipsychotics carry a boxed warning for increased death in older adults with dementia.",
  "Mostly cardiovascular and infection.",
  "Many antipsychotics can prolong the QT interval.",
  "IV haloperidol, ziprasidone.",
  "Quetiapine has a lower risk of metabolic side effects than aripiprazole.",
  "Quetiapine causes more weight gain and metabolic effects than aripiprazole.")

R(PS, "Akathisia is a feeling of inner restlessness caused by antipsychotics.",
  "Propranolol can help.",
  "Valbenazine treats tardive dyskinesia.",
  "VMAT2 inhibitor.",
  "Tardive dyskinesia usually resolves quickly once the antipsychotic is stopped.",
  "Tardive dyskinesia is often persistent and can even worsen briefly after stopping.")

R(PS, "The PHQ-9 is a screening tool for depression.",
  "Nine items.",
  "Electroconvulsive therapy works well for severe depression with psychotic features.",
  "Rapid response.",
  "Electroconvulsive therapy is contraindicated in pregnancy.",
  "ECT is considered safe in pregnancy and is used for severe depression or psychosis.")

R(PS, "SSRIs are first-line for generalized anxiety disorder.",
  "Or SNRIs.",
  "Buspirone does not cause dependence.",
  "Takes weeks to work.",
  "Buspirone relieves acute anxiety within hours.",
  "Buspirone takes 2 to 4 weeks to work and does not help acute anxiety.")

R(PS, "Opioid withdrawal causes dilated pupils, yawning and diarrhea.",
  "Uncomfortable but rarely dangerous.",
  "Buprenorphine can precipitate withdrawal if started too soon after a full agonist.",
  "Partial agonist with high affinity.",
  "Alcohol withdrawal seizures typically start 5 to 7 days after the last drink.",
  "Withdrawal seizures usually start 6 to 48 hours after the last drink. Delirium tremens comes at 48-96 hours.")

R(PS, "Delirium has an acute onset and a fluctuating course.",
  "Often with reversed sleep.",
  "The Confusion Assessment Method (CAM) is used to diagnose delirium.",
  "Inattention is required.",
  "Delirium typically preserves attention while impairing long-term memory.",
  "Inattention is the core feature of delirium.")

# ---------------- Women's health ----------------
R(WH, "Low-dose aspirin from 12 weeks lowers preeclampsia risk in high-risk pregnancies.",
  "Until delivery.",
  "Magnesium sulfate prevents seizures in preeclampsia with severe features.",
  "Watch reflexes.",
  "Preeclampsia does not start after the baby is delivered.",
  "Preeclampsia can appear up to 6 weeks after delivery.")

R(WH, "Estrogen-containing contraceptives are avoided in migraine with aura.",
  "Stroke risk.",
  "Estrogen-containing contraceptives are avoided in women 35 or older who smoke 15 or more cigarettes a day.",
  "Cardiovascular risk.",
  "Combined oral contraceptives raise the risk of ovarian cancer.",
  "They lower ovarian and endometrial cancer risk.")

R(WH, "Vasomotor symptoms are the main indication for menopausal hormone therapy.",
  "Hot flashes.",
  "Women with a uterus need a progestogen with estrogen therapy.",
  "Protects the endometrium.",
  "Transdermal estrogen carries a higher risk of venous thrombosis than oral estrogen.",
  "Transdermal estrogen carries a lower VTE risk because it skips first-pass liver metabolism.")

R(WH, "Gestational diabetes is usually screened for at 24 to 28 weeks.",
  "Earlier if high risk.",
  "Insulin is a preferred treatment for gestational diabetes when diet is not enough.",
  "Metformin crosses the placenta.",
  "Women who had gestational diabetes have no added long-term risk of type 2 diabetes.",
  "They have a much higher lifelong risk and need regular screening.")

R(WH, "Low-molecular-weight heparin is preferred for anticoagulation during pregnancy.",
  "Does not cross the placenta.",
  "Direct oral anticoagulants are avoided in pregnancy.",
  "Limited safety data.",
  "Warfarin is contraindicated during breastfeeding.",
  "Warfarin is compatible with breastfeeding.")

# ---------------- Ophthalmology & ENT ----------------
R(OE, "Acute angle-closure glaucoma can cause halos around lights and a fixed, mid-dilated pupil.",
  "Painful red eye.",
  "Anticholinergic drugs can trigger acute angle-closure glaucoma.",
  "Pupil dilation.",
  "Acute angle-closure glaucoma is treated first with dilating eye drops.",
  "Dilating drops can worsen it. Treat with pressure-lowering drops, acetazolamide and pilocarpine, then laser iridotomy.")

R(OE, "Amaurosis fugax often comes from carotid artery emboli.",
  "Treat like a TIA.",
  "Giant cell arteritis can cause sudden vision loss.",
  "Start steroids urgently.",
  "Central retinal vein occlusion classically shows a cherry-red spot.",
  "A cherry-red spot is classic for central retinal artery occlusion. Vein occlusion shows 'blood and thunder' hemorrhages.")

R(OE, "People with diabetes should have regular retinal exams.",
  "Yearly or every 2 years if normal.",
  "Anti-VEGF injections treat diabetic macular edema.",
  "First-line for center-involving edema.",
  "Cotton-wool spots are hard exudates made of lipid.",
  "Cotton-wool spots are small nerve fiber infarcts. Hard exudates are lipid deposits.")

R(OE, "Sudden sensorineural hearing loss should be treated urgently with steroids.",
  "Within 2 weeks.",
  "An acoustic neuroma typically causes one-sided sensorineural hearing loss.",
  "Bilateral tumors suggest NF2.",
  "In sensorineural hearing loss, the Weber test lateralizes to the affected ear.",
  "In sensorineural loss, Weber lateralizes to the normal ear. It goes to the affected ear in conductive loss.")

R(OE, "Malignant otitis externa mostly affects older adults with diabetes.",
  "Severe ear pain, granulation tissue.",
  "Malignant otitis externa can spread to the skull base and cause cranial nerve palsies.",
  "Often the facial nerve.",
  "Malignant otitis externa is most often caused by Staphylococcus aureus.",
  "Pseudomonas aeruginosa is the usual cause.")

# ---------------- Biostatistics & ethics ----------------
R(BS, "The odds ratio approximates the relative risk when the disease is rare.",
  "Rare disease assumption.",
  "Case-control studies report odds ratios.",
  "Start from outcome.",
  "Cohort studies are the best design for studying very rare diseases.",
  "Case-control studies suit rare diseases. Cohort studies suit rare exposures.")

R(BS, "The positive likelihood ratio equals sensitivity divided by (1 minus specificity).",
  "Independent of prevalence.",
  "A positive likelihood ratio above 10 causes a large rise in probability.",
  "Strong rule-in.",
  "A likelihood ratio of 1 strongly rules in the disease.",
  "An LR of 1 does not change the probability at all.")

R(ET, "Competence is a legal decision made by a court.",
  "Capacity is clinical.",
  "Decision-making capacity is specific to each decision.",
  "Can change over time.",
  "Decision-making capacity must be determined by a psychiatrist.",
  "Any treating physician can assess capacity. Psychiatry helps in hard cases.")

R(ET, "Trained medical interpreters are preferred over family members for clinical conversations.",
  "Accuracy and privacy.",
  "Informed consent can be waived in a true emergency when the patient cannot consent.",
  "Implied consent.",
  "Adult children can override a patient's own valid advance directive.",
  "A valid advance directive reflects the patient's wishes and is followed over family preferences.")

R(ET, "Withholding and withdrawing life-sustaining treatment are considered ethically equivalent.",
  "In US medical ethics.",
  "Giving opioids for comfort at the end of life is supported by the principle of double effect.",
  "Intent is relief.",
  "Withdrawing a ventilator at a patient's request is considered euthanasia under US law.",
  "Stopping unwanted treatment is a patient's right and is not euthanasia.")
