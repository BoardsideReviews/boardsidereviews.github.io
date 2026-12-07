# Fact or Fiction: the round bank.
# Each round = two true statements and one false one (the fiction).
# R(category, fact1, note1, fact2, note2, fiction, correction)
# Rules for writing: the fiction must sound as clinical and as specific as the facts,
# no giveaway words ("always", "never"), similar length, and the facts should be the
# kind of thing that sounds made up.

ROUNDS = []
def R(cat, t1, n1, t2, n2, lie, fix):
    ROUNDS.append({"cat": cat, "facts": [[t1, n1], [t2, n2]], "lie": [lie, fix]})

# ---------------- Cardiology ----------------
R("Cardiology",
  "The most common cardiac manifestation of Lyme disease is atrioventricular block.",
  "Lyme carditis usually shows up as AV block that can fluctuate quickly between degrees.",
  "Pulsus paradoxus can be absent in cardiac tamponade when there is a coexisting atrial septal defect.",
  "An ASD, severe aortic regurgitation, LV dysfunction and positive-pressure ventilation can all blunt pulsus paradoxus.",
  "Kussmaul's sign, a rise in JVP with inspiration, is a classic finding in cardiac tamponade.",
  "Kussmaul's sign is classic for constrictive pericarditis, restrictive cardiomyopathy and RV infarction. It is uncommon in tamponade.")

R("Cardiology",
  "Inhaled amyl nitrite makes the murmur of mitral regurgitation softer.",
  "Amyl nitrite drops afterload, so less blood goes backward across the mitral valve.",
  "The Austin Flint murmur is a mid-diastolic apical rumble heard in severe aortic regurgitation.",
  "The regurgitant jet hits the anterior mitral leaflet and causes a functional mitral stenosis.",
  "The Graham Steell murmur is the early diastolic murmur of aortic regurgitation from syphilitic aortitis.",
  "Graham Steell is the high-pitched early diastolic murmur of pulmonic regurgitation caused by pulmonary hypertension.")

R("Cardiology",
  "Bidirectional ventricular tachycardia is a classic rhythm of digoxin toxicity.",
  "Bidirectional VT points to digoxin toxicity (or catecholaminergic polymorphic VT).",
  "Hypokalemia increases the risk of digoxin toxicity at the same serum digoxin level.",
  "Digoxin and potassium compete at the Na/K-ATPase, so low potassium lets more digoxin bind.",
  "Each vial of digoxin immune Fab binds about 5 mg of digoxin.",
  "Each 40 mg vial binds about 0.5 mg of digoxin, which is why acute overdoses often need many vials.")

R("Cardiology",
  "Wellens T waves often appear when the patient is pain-free and point to a critical proximal LAD stenosis.",
  "Deep or biphasic T waves in V2-V3 after chest pain resolves warn of impending anterior MI. Avoid stress testing.",
  "De Winter T waves, upsloping precordial ST depression with tall symmetric T waves, are a STEMI equivalent.",
  "This pattern usually means an acute proximal LAD occlusion and warrants emergent catheterization.",
  "The type 1 Brugada pattern is coved ST elevation in the inferior leads II, III and aVF.",
  "The type 1 Brugada pattern is coved ST elevation with T-wave inversion in the right precordial leads, V1 and V2.")

R("Cardiology",
  "Bilateral carpal tunnel syndrome often precedes the heart failure of transthyretin cardiac amyloidosis by years.",
  "Carpal tunnel release years before HFpEF is a red flag for ATTR amyloid.",
  "Low QRS voltage despite a thick left ventricle on echocardiography suggests cardiac amyloidosis.",
  "Infiltration thickens the walls without adding myocardium, so voltage stays low.",
  "Technetium pyrophosphate scintigraphy is the test of choice to confirm AL cardiac amyloidosis.",
  "Strong PYP uptake points to ATTR amyloid. AL must be excluded first with serum free light chains and serum and urine immunofixation.")

R("Cardiology",
  "Most atrial myxomas arise from the interatrial septum near the fossa ovalis in the left atrium.",
  "About three quarters of myxomas are left atrial and attached to the septum.",
  "Carney complex links cardiac myxomas with spotty skin pigmentation and endocrine overactivity.",
  "Carney complex is autosomal dominant and usually due to PRKAR1A mutations.",
  "Papillary fibroelastomas most often arise on the tricuspid valve.",
  "Papillary fibroelastomas most often arise on the aortic valve and can embolize, causing stroke.")

R("Cardiology",
  "Gordon syndrome causes hypertension with hyperkalemia and responds very well to thiazides.",
  "Also called pseudohypoaldosteronism type 2, from WNK kinase mutations that overactivate the thiazide-sensitive cotransporter.",
  "Black licorice can cause hypertension with hypokalemia by inhibiting 11-beta-hydroxysteroid dehydrogenase type 2.",
  "Cortisol is no longer inactivated in the kidney and acts on the mineralocorticoid receptor.",
  "In Liddle syndrome, renin is suppressed but plasma aldosterone is high.",
  "Liddle syndrome has low renin and low aldosterone. The epithelial sodium channel is overactive on its own. Treat with amiloride or triamterene.")

R("Cardiology",
  "Streptococcus gallolyticus (bovis) bacteremia or endocarditis is an indication for colonoscopy.",
  "It is strongly linked with colorectal neoplasia.",
  "Kingella and Eikenella are both members of the HACEK group of endocarditis organisms.",
  "HACEK: Haemophilus, Aggregatibacter, Cardiobacterium, Eikenella, Kingella.",
  "Coxiella burnetii endocarditis usually grows within 48 hours on standard blood cultures.",
  "Q fever endocarditis is culture-negative. It is diagnosed with serology, a high phase I IgG titer.")

R("Cardiology",
  "Giant cell myocarditis is associated with thymoma and with inflammatory bowel disease.",
  "It causes fulminant heart failure and VT in young adults and is treated with intense immunosuppression.",
  "Adding colchicine to NSAIDs roughly halves the rate of recurrent pericarditis.",
  "Shown in the COPE, ICAP and CORP trials.",
  "Glucocorticoids are preferred first-line for acute idiopathic pericarditis because they lower recurrence more than NSAIDs.",
  "Glucocorticoids raise the risk of recurrence. First-line is an NSAID or aspirin plus colchicine.")

R("Cardiology",
  "Ostium primum atrial septal defects are associated with left axis deviation on ECG.",
  "Secundum defects tend to show right axis deviation and incomplete right bundle branch block.",
  "A fixed, widely split S2 is the classic auscultatory finding of an atrial septal defect.",
  "Right-sided volume load keeps the pulmonic valve closing late in both phases of respiration.",
  "The ostium secundum defect is the atrial septal defect most associated with Down syndrome.",
  "Down syndrome is classically linked with ostium primum and atrioventricular canal (endocardial cushion) defects.")

R("Cardiology",
  "In constrictive pericarditis, mitral inflow velocity varies with respiration by more than 25%.",
  "Respiratory variation separates constriction from restrictive cardiomyopathy, where variation is minimal.",
  "Prior cardiac surgery and chest radiation are leading causes of constrictive pericarditis in high-income countries.",
  "Idiopathic or viral pericarditis is the other leading cause. TB still dominates worldwide.",
  "A pericardial knock is an early systolic sound heard best at the apex in constrictive pericarditis.",
  "A pericardial knock is an early diastolic sound, heard just after S2, when ventricular filling stops abruptly.")

R("Cardiology",
  "Paradoxical splitting of S2 can occur in severe aortic stenosis.",
  "Prolonged LV ejection delays A2 until after P2.",
  "In severe aortic stenosis the carotid upstroke is weak and delayed (pulsus parvus et tardus).",
  "A late-peaking murmur and a soft or absent A2 also suggest severe disease.",
  "The loudness of an aortic stenosis murmur is the most reliable bedside marker of its severity.",
  "Loudness is unreliable and falls as the ventricle fails. Late peaking, a soft single S2 and a delayed carotid upstroke are better markers.")

# ---------------- Pulmonary ----------------
R("Pulmonary",
  "Swyer-James (MacLeod) syndrome causes a unilateral hyperlucent lung after childhood bronchiolitis obliterans.",
  "The affected lung is small or normal in size with air trapping on expiration.",
  "Yellow nail syndrome combines yellow nails, lymphedema and pleural effusions.",
  "The effusions are often chylous, and bronchiectasis is common.",
  "In adults, pulmonary alveolar proteinosis is most often caused by inherited surfactant protein mutations.",
  "About 90% of adult cases are autoimmune, caused by antibodies against GM-CSF. Whole-lung lavage is the main treatment.")

R("Pulmonary",
  "Hypersensitivity pneumonitis is less common in current smokers.",
  "Smoking seems to blunt the immune response to inhaled antigens.",
  "Sarcoidosis is less common in current smokers.",
  "Like HP, sarcoidosis is less frequent among smokers.",
  "Pulmonary Langerhans cell histiocytosis favors the lung bases and the costophrenic angles.",
  "PLCH, a disease of smokers, favors the upper and middle lobes and spares the costophrenic angles.")

R("Pulmonary",
  "Urinothorax is usually a transudate with a pleural fluid creatinine higher than the serum creatinine.",
  "It follows obstructive uropathy or urinary tract injury, and the fluid often has a low pH.",
  "A parapneumonic effusion with a pleural fluid pH below 7.20 should be drained.",
  "Low pH, glucose below 60 mg/dL, or pus all point to a complicated effusion or empyema.",
  "A pleural fluid triglyceride below 50 mg/dL confirms a chylothorax.",
  "Triglyceride above 110 mg/dL supports chylothorax. Below 50 mg/dL makes it unlikely. Chylomicrons confirm it.")

R("Pulmonary",
  "Chronic beryllium disease can look identical to sarcoidosis on biopsy.",
  "The beryllium lymphocyte proliferation test separates them.",
  "Silicosis raises the risk of tuberculosis.",
  "Silica impairs macrophage killing. Screen silicosis patients for latent TB.",
  "Caplan syndrome is coal workers' pneumoconiosis with rheumatoid-like nodules in patients with systemic lupus erythematosus.",
  "Caplan syndrome is rheumatoid arthritis plus pneumoconiosis (coal, silica or asbestos), causing large peripheral lung nodules.")

R("Pulmonary",
  "Sinus tachycardia is the most common ECG finding in pulmonary embolism.",
  "The S1Q3T3 pattern is uncommon and insensitive.",
  "Westermark sign is focal oligemia beyond an occluded pulmonary artery on chest X-ray.",
  "Hampton's hump, a pleural-based wedge opacity, reflects infarction.",
  "In most healthy pregnancies, D-dimer stays within the normal range through the third trimester.",
  "D-dimer rises steadily through normal pregnancy, so a 'positive' result is common and less useful later in pregnancy.")

R("Pulmonary",
  "Central sleep apnea with Cheyne-Stokes breathing is common in heart failure with reduced ejection fraction.",
  "It reflects a high loop gain from pulmonary congestion and a long circulation time.",
  "In the SERVE-HF trial, adaptive servo-ventilation increased cardiovascular mortality in HFrEF with mainly central apnea.",
  "ASV is contraindicated in symptomatic HFrEF (EF 45% or less) with predominantly central apnea.",
  "Narcolepsy type 1 is marked by high cerebrospinal fluid hypocretin (orexin) levels.",
  "Narcolepsy type 1 has low or absent CSF hypocretin, from loss of hypothalamic orexin neurons. It usually comes with cataplexy.")

R("Pulmonary",
  "Roflumilast, a PDE-4 inhibitor used in COPD, commonly causes weight loss.",
  "Diarrhea, nausea, weight loss and insomnia are its main side effects.",
  "Emphysema from alpha-1 antitrypsin deficiency is typically panlobular and lower-lobe predominant.",
  "Smoking-related emphysema is usually centrilobular and upper-lobe predominant.",
  "PiMZ is the genotype most often responsible for severe alpha-1 antitrypsin deficiency.",
  "Severe deficiency is most often PiZZ. PiMZ carriers have mildly low levels.")

R("Pulmonary",
  "Nitrofurantoin can cause both an acute hypersensitivity pneumonitis and a chronic pulmonary fibrosis.",
  "The acute form comes within days with fever and eosinophilia. The chronic form follows months to years of use.",
  "Anti-MDA5 dermatomyositis is associated with rapidly progressive interstitial lung disease.",
  "Patients often have little or no muscle weakness, with skin ulcers and palmar papules.",
  "Anti-synthetase syndrome is most often associated with anti-Mi-2 antibodies.",
  "Anti-Jo-1 is the most common anti-synthetase antibody. Anti-Mi-2 marks classic dermatomyositis with prominent skin disease.")

R("Pulmonary",
  "Squamous cell lung cancer is the type most associated with PTHrP-mediated hypercalcemia.",
  "Think central squamous tumor with high calcium and suppressed PTH.",
  "Lambert-Eaton syndrome is most associated with small cell lung cancer, and strength improves with repeated effort.",
  "Antibodies against voltage-gated calcium channels cause it. Reflexes can return after brief exercise.",
  "Among lung cancers, SIADH is most associated with squamous cell carcinoma.",
  "SIADH is most associated with small cell lung cancer.")

R("Pulmonary",
  "Pulmonary hypertension is now defined as a resting mean pulmonary artery pressure above 20 mmHg.",
  "The 2022 ESC/ERS definition lowered the threshold from 25 mmHg.",
  "Precapillary pulmonary hypertension requires a pulmonary artery wedge pressure of 15 mmHg or less.",
  "Precapillary PH also requires a PVR above 2 Wood units.",
  "A positive vasoreactivity test is a fall in mean PAP of at least 10 mmHg to 40 mmHg or less, with a fall in cardiac output.",
  "The cardiac output must rise or stay unchanged. Responders, mainly in idiopathic, heritable or drug-induced PAH, can be tried on high-dose calcium channel blockers.")

R("Pulmonary",
  "Legionella pneumonia is classically associated with hyponatremia.",
  "Diarrhea, confusion, high fever and a raised CK are other clues.",
  "The Legionella urinary antigen test detects only Legionella pneumophila serogroup 1.",
  "A negative test does not rule out other serogroups or species.",
  "Legionella pneumonia responds well to beta-lactam antibiotics.",
  "Legionella lives inside cells, so beta-lactams fail. Treat with a fluoroquinolone or azithromycin.")

R("Pulmonary",
  "The diffusing capacity (DLCO) is often elevated in diffuse alveolar hemorrhage.",
  "Hemoglobin in the alveoli takes up carbon monoxide.",
  "Polycythemia and asthma can both raise the DLCO.",
  "More hemoglobin or more pulmonary blood flow raises carbon monoxide uptake.",
  "In emphysema, the DLCO is typically normal or high.",
  "Emphysema destroys the alveolar-capillary surface, so DLCO is low. A normal or high DLCO with obstruction points to asthma.")

# ---------------- Critical care & toxicology ----------------
R("Critical Care",
  "Methylene blue can trigger serotonin syndrome in patients taking SSRIs.",
  "Methylene blue is a potent MAO-A inhibitor.",
  "Methylene blue can cause hemolysis and may not work in patients with G6PD deficiency.",
  "It needs NADPH, which G6PD-deficient cells cannot make well.",
  "Methemoglobinemia drives the pulse oximeter reading toward about 70%, whatever the true saturation.",
  "Pulse oximetry trends toward about 85% in methemoglobinemia. Co-oximetry gives the true value.")

R("Toxicology",
  "Carbon monoxide poisoning gives a falsely normal pulse oximetry reading.",
  "Standard two-wavelength oximeters read carboxyhemoglobin as oxyhemoglobin.",
  "Cyanide poisoning can make venous blood look bright red, with a high venous oxygen saturation.",
  "Cells cannot use oxygen, so less is extracted and lactate rises.",
  "Hydroxocobalamin treats cyanide poisoning by inducing methemoglobinemia.",
  "Hydroxocobalamin binds cyanide to form cyanocobalamin, which the kidneys excrete. Nitrites are the antidotes that induce methemoglobin.")

R("Toxicology",
  "Salicylate toxicity classically causes a mixed respiratory alkalosis and anion gap metabolic acidosis.",
  "Salicylates stimulate the respiratory center directly.",
  "Fomepizole works by blocking alcohol dehydrogenase.",
  "This stops methanol and ethylene glycol from becoming toxic acids.",
  "Isopropyl alcohol ingestion classically causes a high anion gap metabolic acidosis.",
  "Isopropyl alcohol becomes acetone, giving ketosis and an osmolar gap without acidosis.")

R("Toxicology",
  "Lithium is well removed by hemodialysis.",
  "It is small, water-soluble and not protein-bound.",
  "Thiazide diuretics and NSAIDs can raise lithium levels.",
  "So can ACE inhibitors and dehydration.",
  "Activated charcoal binds lithium well and is a mainstay of treatment for acute lithium overdose.",
  "Charcoal does not bind lithium (or iron, alcohols or potassium). Whole bowel irrigation can be used for sustained-release overdoses.")

R("Critical Care",
  "Angiotensin II (Giapreza) carries a warning for arterial and venous thrombosis.",
  "Thromboembolic events were more common with angiotensin II in ATHOS-3. Give VTE prophylaxis.",
  "Methylene blue has been used as a rescue vasopressor in refractory vasoplegia.",
  "It blocks nitric oxide-driven vasodilation, for example after cardiopulmonary bypass.",
  "Vasopressin raises blood pressure mainly through V2 receptors on vascular smooth muscle.",
  "Vasoconstriction is through V1 receptors. V2 receptors in the collecting duct handle water reabsorption.")

R("Critical Care",
  "In PROSEVA, prone positioning for at least 16 hours a day lowered mortality in severe ARDS.",
  "The patients had a P/F ratio below 150 mmHg.",
  "The Berlin definition grades ARDS by the P/F ratio measured on a PEEP of at least 5 cmH2O.",
  "Mild 200-300, moderate 100-200, severe 100 or below.",
  "In the ARDSNet ARMA trial, low tidal volume was set at 6 mL/kg of actual body weight.",
  "The 6 mL/kg target used predicted body weight, which is based on height and sex.")

R("Critical Care",
  "Cyproheptadine, a serotonin antagonist, is used as an antidote in serotonin syndrome.",
  "Benzodiazepines and stopping the offending drug come first.",
  "Hyperreflexia and clonus point to serotonin syndrome, while neuroleptic malignant syndrome causes lead-pipe rigidity with reduced reflexes.",
  "Clonus, especially inducible ankle clonus, is the key finding in the Hunter criteria.",
  "Serotonin syndrome usually develops gradually over 1 to 2 weeks after a dose change.",
  "Serotonin syndrome usually starts within 24 hours, often within hours. NMS is the one that evolves over days.")

R("Critical Care",
  "Hypophosphatemia is the hallmark electrolyte problem of refeeding syndrome.",
  "Insulin drives phosphate into cells. Hypokalemia and hypomagnesemia often follow.",
  "Hypomagnesemia can make hypokalemia hard to correct.",
  "Low magnesium lets potassium leak out through ROMK channels in the kidney.",
  "Alcohol use disorder and malnutrition lower the risk of osmotic demyelination during sodium correction.",
  "Alcohol use disorder, malnutrition, hypokalemia, advanced liver disease and a sodium of 105 or less all raise the risk.")

R("Critical Care",
  "Propofol infusion syndrome causes metabolic acidosis, rhabdomyolysis, hyperkalemia and arrhythmias.",
  "Risk rises with high doses for long periods. Stop propofol if it is suspected.",
  "Propofol provides about 1.1 kcal per mL from its lipid emulsion.",
  "Count it as calories when you plan nutrition.",
  "Dexmedetomidine causes significant respiratory depression at standard sedation doses.",
  "Dexmedetomidine causes little respiratory depression. Bradycardia and hypotension are its main side effects.")

R("Toxicology",
  "High-dose insulin euglycemia therapy is used for beta-blocker and calcium channel blocker overdose.",
  "Insulin improves myocardial use of glucose and contractility.",
  "Glucagon is a traditional antidote for beta-blocker overdose.",
  "It raises cAMP without going through beta receptors. Vomiting is common.",
  "Calcium channel blocker overdose typically causes hypoglycemia.",
  "CCB overdose causes hyperglycemia, because blocking calcium channels in beta cells reduces insulin release. The glucose level tracks severity.")

# ---------------- Nephrology ----------------
R("Nephrology",
  "Type 4 renal tubular acidosis is associated with hyperkalemia.",
  "It reflects low aldosterone or aldosterone resistance, as in diabetic kidney disease.",
  "Proximal (type 2) RTA can be part of Fanconi syndrome, with glycosuria, aminoaciduria and phosphaturia.",
  "Causes include multiple myeloma, tenofovir and ifosfamide.",
  "In distal (type 1) RTA, urine pH typically falls below 5.5 during systemic acidosis.",
  "Distal RTA cannot acidify the urine, so pH stays above 5.5 despite acidosis. It is linked to calcium phosphate stones.")

R("Nephrology",
  "Uric acid stones are invisible on plain X-ray but visible on CT.",
  "Treat with urine alkalinization.",
  "Indinavir stones can be invisible even on non-contrast CT.",
  "They are one of the few stones CT can miss.",
  "Cystine stones form more easily in alkaline urine, so urine alkalinization should be avoided.",
  "Cystine dissolves better in alkaline urine. Alkalinization to pH 7 or higher plus high fluid intake is the mainstay of treatment.")

R("Nephrology",
  "Post-streptococcal glomerulonephritis typically has a low C3 with a normal C4.",
  "Complement usually normalizes within 8 weeks. If it does not, think of C3 glomerulopathy.",
  "Minimal change disease is associated with NSAIDs and Hodgkin lymphoma.",
  "In adults, secondary causes should be sought.",
  "In adults, primary membranous nephropathy is most often driven by anti-GBM antibodies.",
  "Primary membranous nephropathy is driven by anti-PLA2R antibodies in about 70% of cases.")

R("Nephrology",
  "In IgA nephropathy, visible hematuria often starts within 1 to 3 days of an upper respiratory infection.",
  "This 'synpharyngitic' timing differs from post-streptococcal GN, which follows by 1 to 3 weeks.",
  "Fabry disease shows lamellated 'zebra bodies' in podocytes on electron microscopy.",
  "Fabry is an X-linked alpha-galactosidase A deficiency.",
  "Alport syndrome is caused by mutations in the genes for type I collagen.",
  "Alport syndrome is caused by type IV collagen mutations (most often COL4A5, X-linked), causing hematuria, hearing loss and eye findings.")

R("Nephrology",
  "Beer potomania causes hyponatremia because of very low solute intake.",
  "The kidneys cannot excrete enough free water without solute.",
  "A urine osmolality below 100 mOsm/kg in hyponatremia suggests primary polydipsia or low solute intake.",
  "Dilute urine means ADH is appropriately suppressed.",
  "In SIADH, serum uric acid is typically elevated.",
  "Serum uric acid is typically low (below 4 mg/dL) in SIADH, from volume expansion and increased urate clearance.")

R("Nephrology",
  "Pseudohyperkalemia can occur with very high platelet or white blood cell counts.",
  "Potassium leaks from cells in the tube. Check a plasma (heparinized) sample.",
  "Familial hypocalciuric hypercalcemia has a calcium-to-creatinine clearance ratio below 0.01.",
  "This separates FHH from primary hyperparathyroidism, which is usually above 0.02.",
  "Hypercalcemia in sarcoidosis is driven by increased 24,25-dihydroxyvitamin D.",
  "Granuloma macrophages make 1-alpha-hydroxylase, which raises 1,25-dihydroxyvitamin D (calcitriol).")

R("Nephrology",
  "A fractional excretion of sodium below 1% can occur in contrast nephropathy and rhabdomyolysis despite tubular injury.",
  "So FENa is not a perfect marker of prerenal disease.",
  "Muddy brown granular casts suggest acute tubular necrosis.",
  "They are made of sloughed tubular cells.",
  "Absence of urine eosinophils reliably rules out acute interstitial nephritis.",
  "Urine eosinophils are neither sensitive nor specific for AIN. Biopsy is the definitive test.")

R("Nephrology",
  "Tacrolimus and cyclosporine cause hypomagnesemia and hyperkalemia.",
  "They also cause hypertension and tremor.",
  "Calcineurin inhibitors cause afferent arteriolar vasoconstriction.",
  "This lowers GFR acutely, and long-term use causes fibrosis.",
  "Starting diltiazem typically lowers tacrolimus levels.",
  "Diltiazem inhibits CYP3A4 and raises tacrolimus levels. Rifampin and phenytoin lower them.")

R("Nephrology",
  "Bartter syndrome behaves like taking a loop diuretic.",
  "It is a defect in the thick ascending limb Na-K-2Cl cotransporter or a related channel.",
  "Gitelman syndrome causes hypomagnesemia and hypocalciuria.",
  "It mimics a thiazide, with a defect in the NCC cotransporter.",
  "Bartter syndrome causes hypocalciuria.",
  "Bartter syndrome causes hypercalciuria, like loop diuretics. Hypocalciuria is the clue to Gitelman syndrome.")

# ---------------- Gastroenterology & hepatology ----------------
R("Hepatology",
  "Wilson disease can present as acute liver failure with Coombs-negative hemolysis and a low alkaline phosphatase.",
  "An alkaline phosphatase-to-bilirubin ratio below 4 is a clue.",
  "Most patients with neurologic Wilson disease have Kayser-Fleischer rings.",
  "Rings are present in about 95% with neurologic disease, but far fewer with liver disease alone.",
  "Wilson disease is inherited in an autosomal dominant pattern.",
  "Wilson disease is autosomal recessive, from mutations in ATP7B.")

R("Hepatology",
  "Hepatitis B infection can cause polyarteritis nodosa.",
  "HBV-associated PAN is treated with antivirals plus short-course immunosuppression.",
  "Hepatitis C is associated with porphyria cutanea tarda.",
  "PCT shows blistering on sun-exposed skin.",
  "Hepatitis B is the virus most associated with mixed cryoglobulinemia.",
  "Mixed cryoglobulinemia is most associated with hepatitis C.")

R("Hepatology",
  "A serum-ascites albumin gradient of 1.1 g/dL or more points to portal hypertension.",
  "A SAAG below 1.1 suggests peritoneal causes such as cancer or TB.",
  "An ascitic fluid total protein below 1.5 g/dL raises the risk of spontaneous bacterial peritonitis.",
  "Low protein means fewer opsonins in the fluid.",
  "Secondary bacterial peritonitis typically grows a single organism on culture.",
  "Secondary peritonitis (perforation or abscess) is typically polymicrobial. SBP is usually a single organism.")

R("Hepatology",
  "Albumin given with antibiotics in spontaneous bacterial peritonitis lowers rates of kidney failure and death.",
  "Give 1.5 g/kg on day 1 and 1 g/kg on day 3.",
  "Terlipressin is used to treat hepatorenal syndrome.",
  "It is given with albumin. Watch oxygenation because it can cause respiratory failure.",
  "Hepatorenal syndrome typically has a urine sodium above 40 mEq/L.",
  "Urine sodium is typically low (often below 10 mEq/L) in HRS, which has a prerenal physiology.")

R("Gastroenterology",
  "Celiac disease can present as iron deficiency anemia that does not respond to oral iron.",
  "Iron is absorbed in the duodenum, where celiac damage is worst.",
  "Dermatitis herpetiformis is the skin manifestation of celiac disease.",
  "It causes itchy vesicles on the elbows, knees and buttocks and responds to dapsone.",
  "A total IgA level is unnecessary when screening for celiac disease with tTG-IgA.",
  "Check total IgA. IgA deficiency is more common in celiac disease and causes false-negative tTG-IgA. Use IgG-based tests in that case.")

R("Gastroenterology",
  "Whipple disease shows PAS-positive foamy macrophages in the small bowel.",
  "It is caused by Tropheryma whipplei.",
  "Oculomasticatory myorhythmia is considered pathognomonic of Whipple disease.",
  "Rhythmic eye movements with jaw contractions.",
  "Whipple disease most often affects young women.",
  "Whipple disease most often affects middle-aged white men.")

R("Gastroenterology",
  "A triglyceride level above 1,000 mg/dL can cause acute pancreatitis.",
  "Insulin infusion or plasmapheresis can lower it quickly.",
  "IgG4-related autoimmune pancreatitis responds to glucocorticoids.",
  "It can mimic pancreatic cancer with a sausage-shaped pancreas.",
  "The serum lipase level correlates with the severity of acute pancreatitis.",
  "Lipase and amylase levels are useful for diagnosis but not for predicting severity.")

R("Gastroenterology",
  "Heyde syndrome links aortic stenosis with GI bleeding from angiodysplasia.",
  "Shear stress across the valve breaks down von Willebrand multimers. Valve replacement often stops the bleeding.",
  "A Dieulafoy lesion is most often in the proximal stomach along the lesser curvature.",
  "It is a large tortuous artery that erodes through normal mucosa.",
  "Hemobilia classically presents with fever, jaundice and right upper quadrant pain.",
  "That is Charcot's triad of cholangitis. Hemobilia's Quincke triad is right upper quadrant pain, jaundice and upper GI bleeding.")

R("Hepatology",
  "Chronic heavy alcohol use increases the risk of acetaminophen liver injury.",
  "Alcohol induces CYP2E1 and depletes glutathione.",
  "N-acetylcysteine is most effective when started within 8 hours of an acetaminophen overdose.",
  "It still helps later, even in established liver failure.",
  "The Rumack-Matthew nomogram can be used to assess risk after repeated supratherapeutic acetaminophen ingestion.",
  "The nomogram applies only to a single acute ingestion with a known time, plotted from 4 hours on.")

R("Gastroenterology",
  "Primary sclerosing cholangitis is more strongly associated with ulcerative colitis than with Crohn's disease.",
  "Most PSC patients have IBD, usually UC.",
  "Smoking seems to protect against ulcerative colitis but worsens Crohn's disease.",
  "Stopping smoking is one of the most effective measures in Crohn's.",
  "Ileal Crohn's disease lowers urinary oxalate and protects against oxalate kidney stones.",
  "Fat malabsorption binds calcium in the gut, so more oxalate is absorbed (enteric hyperoxaluria) and calcium oxalate stones form.")

R("Gastroenterology",
  "Achalasia gives a 'bird's beak' narrowing on barium swallow.",
  "The LES fails to relax and the esophagus above dilates.",
  "Chagas disease can cause an achalasia-like megaesophagus.",
  "Trypanosoma cruzi destroys myenteric neurons.",
  "Achalasia manometry shows increased peristalsis with a low resting LES pressure.",
  "Achalasia shows absent peristalsis with incomplete LES relaxation. Resting LES pressure is often high.")

# ---------------- Endocrinology ----------------
R("Endocrinology",
  "Amiodarone is about 37% iodine by weight.",
  "A 200 mg tablet releases about 6 mg of free iodine, far above daily needs.",
  "Type 2 amiodarone-induced thyrotoxicosis is a destructive thyroiditis that responds to glucocorticoids.",
  "Type 1 is iodine-driven hormone synthesis and is treated with thionamides.",
  "Type 1 amiodarone-induced thyrotoxicosis shows absent vascularity on color Doppler ultrasound.",
  "Type 1 shows normal or increased vascularity. Absent vascularity suggests the destructive type 2.")

R("Endocrinology",
  "High-dose biotin supplements can make thyroid tests falsely look like hyperthyroidism.",
  "Biotin lowers TSH in sandwich assays and raises T4 and T3 in competitive assays.",
  "In euthyroid sick syndrome, a low T3 is usually the first abnormality.",
  "Less T4 is converted to T3 in illness.",
  "Radioactive iodine uptake is high in subacute (de Quervain) thyroiditis.",
  "Uptake is low in thyroiditis, because hormone leaks out of damaged follicles rather than being made.")

R("Endocrinology",
  "Etomidate suppresses adrenal steroid production by inhibiting 11-beta-hydroxylase.",
  "A single induction dose can suppress cortisol for about a day.",
  "Mineralocorticoid replacement is usually not needed in secondary adrenal insufficiency.",
  "The renin-angiotensin system still drives aldosterone.",
  "Hyperpigmentation is a typical feature of secondary (pituitary) adrenal insufficiency.",
  "Hyperpigmentation comes from high ACTH, so it occurs in primary (Addison) disease, not secondary.")

R("Endocrinology",
  "In pheochromocytoma, beta-blockers should not be started before alpha-blockade.",
  "Unopposed alpha stimulation can cause a hypertensive crisis.",
  "Metyrosine inhibits tyrosine hydroxylase and lowers catecholamine synthesis.",
  "It is sometimes added before surgery.",
  "Labetalol is a good first drug in pheochromocytoma because it blocks alpha receptors more than beta receptors.",
  "Labetalol blocks beta more than alpha (about 3:1 oral, 7:1 IV), so it is not a good first drug. Start with phenoxybenzamine or doxazosin.")

R("Endocrinology",
  "Hungry bone syndrome can cause severe hypocalcemia after parathyroidectomy.",
  "Bone rapidly takes up calcium, phosphate and magnesium once PTH falls.",
  "Stopping denosumab can lead to rebound multiple vertebral fractures.",
  "Follow with a bisphosphonate when stopping it.",
  "Bisphosphonates are first-line for severe hypercalcemia because they lower calcium within hours.",
  "Bisphosphonates take 2 to 4 days to work. IV fluids and calcitonin act within hours.")

R("Endocrinology",
  "SGLT2 inhibitors can cause euglycemic diabetic ketoacidosis.",
  "Hold them before surgery and during acute illness.",
  "Fournier gangrene is a rare reported adverse effect of SGLT2 inhibitors.",
  "It is a necrotizing infection of the perineum.",
  "GLP-1 receptor agonists are contraindicated with a personal or family history of papillary thyroid cancer.",
  "The boxed warning is for medullary thyroid cancer and MEN2, based on rodent C-cell tumors.")

R("Endocrinology",
  "Very large prolactinomas can give a falsely low prolactin level because of the hook effect.",
  "Diluting the sample reveals the true high level.",
  "Failure to lactate after delivery is often the first sign of Sheehan syndrome.",
  "Postpartum hemorrhage causes pituitary infarction.",
  "Bromocriptine is preferred over cabergoline for prolactinomas outside pregnancy because it is more effective.",
  "Cabergoline is more effective and better tolerated and is first-line. Bromocriptine is mainly used when pregnancy is planned.")

R("Endocrinology",
  "MEN2B includes mucosal neuromas and a marfanoid body habitus.",
  "MEN2B also has medullary thyroid cancer and pheochromocytoma, but not hyperparathyroidism.",
  "MEN1 includes tumors of the parathyroids, the pituitary and the pancreas.",
  "The 'three Ps'.",
  "MEN2A is caused by mutations in the menin gene.",
  "MEN2A and MEN2B are caused by RET proto-oncogene mutations. Menin mutations cause MEN1.")

R("Endocrinology",
  "Non-islet cell tumors that secrete IGF-2 can cause hypoglycemia with low insulin and low C-peptide.",
  "Large mesenchymal tumors are the classic cause.",
  "Surreptitious sulfonylurea use causes hypoglycemia with high insulin and high C-peptide.",
  "A sulfonylurea screen separates it from insulinoma.",
  "Hypoglycemia from injected insulin comes with a high C-peptide level.",
  "Injected insulin suppresses the body's own insulin, so C-peptide is low.")

R("Endocrinology",
  "Hyperthyroidism can cause mild hypercalcemia.",
  "Thyroid hormone increases bone turnover.",
  "Hypothyroidism can cause hyponatremia and a raised creatine kinase.",
  "It can also raise LDL cholesterol.",
  "Smoking lowers the risk of Graves' ophthalmopathy.",
  "Smoking raises the risk and severity of Graves' ophthalmopathy and weakens the response to treatment.")

# ---------------- Hematology ----------------
R("Hematology",
  "Heparin-induced thrombocytopenia causes thrombosis more often than bleeding.",
  "Stop all heparin and start a non-heparin anticoagulant.",
  "In typical HIT, the platelet count falls 5 to 10 days after heparin is started.",
  "It can start sooner if heparin was given in the last 100 days.",
  "In HIT, the platelet count usually falls below 20,000/µL.",
  "HIT usually causes a moderate fall, with a median nadir around 50,000 to 60,000/µL. Counts below 20,000 suggest another cause.")

R("Hematology",
  "Thrombotic thrombocytopenic purpura is caused by ADAMTS13 activity below 10%.",
  "Usually from an autoantibody against ADAMTS13.",
  "Caplacizumab treats TTP by targeting von Willebrand factor.",
  "It blocks vWF binding to platelets.",
  "In TTP, the PT and aPTT are typically prolonged.",
  "Coagulation tests are typically normal in TTP. Prolonged times suggest DIC.")

R("Hematology",
  "Paroxysmal nocturnal hemoglobinuria results from a PIGA mutation with loss of CD55 and CD59.",
  "The cells lose protection from complement.",
  "Eculizumab raises the risk of meningococcal infection.",
  "Vaccinate before starting a complement inhibitor.",
  "The Ham test is still preferred to diagnose PNH because flow cytometry misses small clones.",
  "Flow cytometry for GPI-anchored proteins (with FLAER) is the gold standard and detects even small clones.")

R("Hematology",
  "Cold agglutinin disease is usually IgM-mediated and can follow Mycoplasma or EBV infection.",
  "Agglutination is worse in the cold.",
  "Warm autoimmune hemolytic anemia is usually caused by IgG antibodies.",
  "It is treated with glucocorticoids, then rituximab.",
  "Paroxysmal cold hemoglobinuria is caused by an IgM cold agglutinin.",
  "PCH is caused by the IgG Donath-Landsteiner antibody, which binds in the cold and lyses on warming.")

R("Hematology",
  "Lead poisoning causes basophilic stippling of red cells.",
  "It also causes a microcytic anemia and abdominal pain.",
  "Isoniazid can cause sideroblastic anemia.",
  "It interferes with pyridoxine, which heme synthesis needs.",
  "Zinc deficiency is a recognized cause of copper deficiency anemia and myelopathy.",
  "Zinc excess causes copper deficiency. Zinc induces metallothionein in gut cells, which traps copper.")

R("Hematology",
  "Factor V Leiden is the most common inherited thrombophilia in people of European descent.",
  "It causes resistance to activated protein C.",
  "Antithrombin deficiency can cause resistance to heparin.",
  "Heparin works through antithrombin.",
  "Warfarin skin necrosis happens because warfarin first causes a rapid fall in factor II.",
  "It happens because protein C, with a short half-life, falls first. Factor II has the longest half-life and falls last.")

R("Hematology",
  "Transfusion-related acute lung injury occurs within 6 hours of transfusion.",
  "Donor antibodies against recipient white cells are a common trigger.",
  "TACO tends to cause hypertension and a raised BNP, while TRALI tends to cause hypotension.",
  "TACO responds to diuretics.",
  "Leukoreduction alone reliably prevents transfusion-associated graft-versus-host disease.",
  "Irradiation of blood products prevents TA-GVHD. Leukoreduction alone does not.")

R("Hematology",
  "A transferrin saturation above 45% is the best first screening test for hereditary hemochromatosis.",
  "Then check ferritin and HFE genotype.",
  "Vibrio vulnificus infections are more severe in people with hemochromatosis.",
  "Iron overload helps the organism grow.",
  "Phlebotomy usually reverses the arthropathy of hemochromatosis.",
  "Arthropathy (classically the 2nd and 3rd MCP joints) and hypogonadism usually do not improve with phlebotomy.")

R("Hematology",
  "Andexanet alfa can reverse factor Xa inhibitors.",
  "It acts as a decoy factor Xa.",
  "Idarucizumab reverses dabigatran.",
  "It is a monoclonal antibody fragment.",
  "Protamine fully reverses enoxaparin.",
  "Protamine only partly reverses enoxaparin (about 60%). It fully reverses unfractionated heparin.")

R("Hematology",
  "Howell-Jolly bodies on a blood smear suggest asplenia.",
  "They are nuclear remnants the spleen normally removes.",
  "Asplenic patients should be vaccinated against pneumococcus, meningococcus and Haemophilus influenzae type b.",
  "They are at risk of overwhelming post-splenectomy infection.",
  "Before elective splenectomy, these vaccines work best when given the day before surgery.",
  "They should be given at least 2 weeks before elective splenectomy, or 2 weeks after if surgery is urgent.")

# ---------------- Oncology ----------------
R("Oncology",
  "Checkpoint inhibitor colitis is treated with glucocorticoids, adding infliximab or vedolizumab if refractory.",
  "Stop the checkpoint inhibitor for severe colitis.",
  "Checkpoint inhibitor myocarditis is rare but has a high mortality.",
  "It often comes with myositis or myasthenia-like features.",
  "Immune checkpoint inhibitor hypophysitis is most common with PD-1 inhibitors.",
  "Hypophysitis is most common with CTLA-4 inhibitors such as ipilimumab.")

R("Oncology",
  "Rasburicase is contraindicated in G6PD deficiency.",
  "It can cause hemolysis and methemoglobinemia.",
  "Tumor lysis syndrome causes hyperkalemia, hyperphosphatemia, hyperuricemia and hypocalcemia.",
  "Calcium falls as it binds phosphate.",
  "Urine alkalinization is routinely recommended to prevent tumor lysis syndrome.",
  "Alkalinization is no longer recommended because it promotes calcium phosphate deposits. Use fluids and allopurinol or rasburicase.")

R("Oncology",
  "Trastuzumab cardiotoxicity is often reversible after the drug is stopped.",
  "It is not dose-dependent.",
  "Anthracycline cardiotoxicity is dose-dependent and usually irreversible.",
  "Dexrazoxane can reduce it.",
  "A high inspired oxygen fraction lowers the risk of bleomycin lung toxicity.",
  "High oxygen raises the risk of bleomycin lung injury. Use the lowest oxygen that keeps saturation acceptable.")

R("Oncology",
  "Anti-Hu antibodies are associated with small cell lung cancer.",
  "They cause encephalomyelitis and sensory neuronopathy.",
  "Anti-Yo antibodies cause cerebellar degeneration in women with ovarian or breast cancer.",
  "They target Purkinje cells.",
  "Anti-NMDA receptor encephalitis is most associated with small cell lung cancer.",
  "Anti-NMDA receptor encephalitis is most associated with ovarian teratoma.")

R("Oncology",
  "Superior vena cava syndrome is most often caused by cancer, especially lung cancer and lymphoma.",
  "Indwelling catheters and pacemaker leads are a growing cause.",
  "A Pancoast tumor can cause Horner syndrome.",
  "It invades the sympathetic chain at the lung apex.",
  "In suspected metastatic spinal cord compression, an MRI focused on the painful level is the recommended scan.",
  "Image the whole spine. Many patients have compression at more than one level.")

R("Oncology",
  "Differentiation syndrome can occur with both ATRA and arsenic trioxide.",
  "It causes fever, pulmonary infiltrates and weight gain. Treat with dexamethasone.",
  "Acute promyelocytic leukemia is defined by the t(15;17) PML-RARA fusion.",
  "DIC is common at diagnosis.",
  "Hairy cell leukemia classically presents with massive lymphadenopathy.",
  "Hairy cell leukemia presents with splenomegaly and pancytopenia, often with monocytopenia. Lymphadenopathy is uncommon.")

R("Oncology",
  "Multiple myeloma can cause a low anion gap.",
  "Positively charged IgG paraproteins add unmeasured cations.",
  "Hyperviscosity is more common in Waldenström macroglobulinemia than in multiple myeloma.",
  "IgM is a large pentamer.",
  "A bone scan is the best way to find myeloma bone lesions.",
  "Myeloma lesions are purely lytic, so bone scans miss them. Use whole-body low-dose CT, MRI or PET-CT.")

# ---------------- Infectious disease ----------------
R("Infectious Disease",
  "Capnocytophaga canimorsus sepsis after a dog bite is especially severe in asplenic patients.",
  "It can cause fulminant sepsis with DIC.",
  "Pasteurella multocida is a common cause of infection after cat bites.",
  "Infection often starts within 24 hours.",
  "Bartonella henselae causes rat-bite fever.",
  "Bartonella henselae causes cat scratch disease. Rat-bite fever is Streptobacillus moniliformis.")

R("Infectious Disease",
  "Daptomycin should not be used for pneumonia because lung surfactant inactivates it.",
  "It works for bacteremia and endocarditis, not lung infections.",
  "Tigecycline carries an FDA boxed warning for increased all-cause mortality.",
  "Use it only when there are no good alternatives.",
  "The main dose-limiting toxicity of linezolid is nephrotoxicity.",
  "Linezolid's main toxicities are myelosuppression (mostly thrombocytopenia), neuropathy, lactic acidosis and serotonin syndrome.")

R("Infectious Disease",
  "Listeria meningitis needs ampicillin because cephalosporins do not cover Listeria.",
  "Add ampicillin for patients over 50, pregnant patients or immunocompromised patients.",
  "Dexamethasone given with or just before antibiotics lowers mortality in pneumococcal meningitis.",
  "It also reduces hearing loss.",
  "Cryptococcal meningitis typically has a low opening pressure.",
  "Opening pressure is often high in cryptococcal meningitis. Repeated lumbar punctures to lower it improve survival.")

R("Infectious Disease",
  "Histoplasmosis is endemic in the Ohio and Mississippi River valleys.",
  "It is linked with bird and bat droppings.",
  "Blastomycosis can cause verrucous skin lesions.",
  "It shows broad-based budding yeast.",
  "Erythema nodosum in coccidioidomycosis signals a high risk of dissemination.",
  "Erythema nodosum signals a strong immune response and a lower risk of dissemination.")

R("Infectious Disease",
  "Babesiosis can be severe in asplenic patients.",
  "It shows 'Maltese cross' forms in red cells.",
  "Ehrlichiosis commonly causes leukopenia, thrombocytopenia and raised transaminases.",
  "Treat with doxycycline.",
  "Erythema migrans should be confirmed by serology before treatment.",
  "Erythema migrans is a clinical diagnosis. Serology is often negative early, so treat without testing.")

R("Infectious Disease",
  "Ethambutol can cause optic neuritis with loss of red-green color vision.",
  "Check visual acuity and color vision at baseline.",
  "Pyridoxine prevents the peripheral neuropathy caused by isoniazid.",
  "Give it to people at risk, such as those with diabetes, alcohol use or pregnancy.",
  "A characteristic adverse effect of pyrazinamide is hypouricemia.",
  "Pyrazinamide causes hyperuricemia and can trigger gout. It also causes liver injury.")

R("Infectious Disease",
  "Abacavir requires HLA-B*57:01 testing before it is started.",
  "Positive patients are at high risk of a hypersensitivity reaction.",
  "PJP prophylaxis is indicated when the CD4 count is below 200 cells/µL.",
  "TMP-SMX is first choice.",
  "MAC prophylaxis is recommended for everyone with a CD4 below 50, even if ART is started right away.",
  "MAC prophylaxis is no longer recommended for people who start ART right away.")

R("Infectious Disease",
  "Malaria from Plasmodium vivax or P. ovale needs primaquine or tafenoquine to clear liver hypnozoites.",
  "Otherwise relapses can occur months later.",
  "G6PD testing is required before primaquine.",
  "Primaquine can cause hemolysis in G6PD deficiency.",
  "Typhoid fever classically causes a heart rate faster than expected for the fever.",
  "Typhoid fever classically causes relative bradycardia (Faget sign).")

R("Infectious Disease",
  "Ceftriaxone can cause biliary sludge (pseudolithiasis).",
  "It precipitates as a calcium salt in bile.",
  "Clindamycin is one of the antibiotics most associated with C. difficile infection.",
  "Fluoroquinolones and cephalosporins are also high-risk.",
  "Aminoglycosides work well in anaerobic environments such as abscesses.",
  "Aminoglycosides need oxygen-dependent transport to enter bacteria, so they work poorly against anaerobes and in abscesses.")

R("Infectious Disease",
  "Leptospirosis can cause Weil disease, with jaundice, kidney failure and bleeding.",
  "Exposure to water contaminated by animal urine is the risk factor.",
  "Brucellosis is associated with unpasteurized dairy products.",
  "It causes undulant fever and sacroiliitis.",
  "Most human Q fever is caught from tick bites.",
  "Most human Q fever comes from inhaling dust contaminated by birth products of cattle, sheep and goats.")

R("Infectious Disease",
  "The Jarisch-Herxheimer reaction can occur within hours of starting treatment for syphilis.",
  "Fever and myalgias come from the release of bacterial products.",
  "Doxycycline post-exposure prophylaxis reduces syphilis and chlamydia in men who have sex with men.",
  "It is taken within 72 hours after sex.",
  "Benzathine penicillin G is the recommended treatment for neurosyphilis.",
  "Neurosyphilis needs IV aqueous penicillin G for 10 to 14 days. Benzathine penicillin does not reach adequate CSF levels.")

# ---------------- Rheumatology ----------------
R("Rheumatology",
  "Anti-CCP antibodies are more specific for rheumatoid arthritis than rheumatoid factor.",
  "They can appear years before arthritis.",
  "Felty syndrome is rheumatoid arthritis with splenomegaly and neutropenia.",
  "It occurs in long-standing seropositive RA.",
  "Rheumatoid arthritis commonly causes subluxation of the lumbar spine.",
  "RA affects the cervical spine (atlantoaxial subluxation) and largely spares the thoracic and lumbar spine.")

R("Rheumatology",
  "Drug-induced lupus is associated with anti-histone antibodies.",
  "Classic causes are procainamide, hydralazine and isoniazid.",
  "Maternal anti-Ro (SSA) antibodies are associated with congenital heart block.",
  "Hydroxychloroquine may lower the risk.",
  "Kidney and central nervous system involvement are typical of procainamide-induced lupus.",
  "Drug-induced lupus usually spares the kidneys and CNS. Arthralgia, serositis and fever are typical.")

R("Rheumatology",
  "Calcium pyrophosphate crystals are rhomboid and weakly positively birefringent.",
  "Gout crystals are needle-shaped and negatively birefringent.",
  "Hemochromatosis is associated with calcium pyrophosphate deposition disease.",
  "So are hyperparathyroidism and hypophosphatasia.",
  "Hypermagnesemia is a classic metabolic association of calcium pyrophosphate deposition disease.",
  "Hypomagnesemia, not hypermagnesemia, is associated with CPPD.")

R("Rheumatology",
  "In suspected giant cell arteritis, glucocorticoids should start before the biopsy.",
  "The biopsy stays positive for at least 1 to 2 weeks on treatment.",
  "Tocilizumab is approved to treat giant cell arteritis.",
  "It allows lower steroid doses.",
  "Polymyalgia rheumatica typically causes marked proximal muscle weakness with a high CK.",
  "PMR causes pain and stiffness, not true weakness, and the CK is normal. ESR and CRP are high.")

R("Rheumatology",
  "Eosinophilic granulomatosis with polyangiitis is associated with adult-onset asthma.",
  "It also has eosinophilia and neuropathy.",
  "Microscopic polyangiitis is most often MPO-ANCA positive.",
  "It does not form granulomas.",
  "Granulomatosis with polyangiitis is most often MPO-ANCA (p-ANCA) positive.",
  "GPA is most often PR3-ANCA (c-ANCA) positive.")

R("Rheumatology",
  "A positive pathergy test supports the diagnosis of Behçet disease.",
  "A papule or pustule forms 24 to 48 hours after a needle prick.",
  "Reactive arthritis can follow Chlamydia or Shigella infection.",
  "It is associated with HLA-B27.",
  "The back pain of ankylosing spondylitis improves with rest and worsens with activity.",
  "Inflammatory back pain improves with activity and worsens with rest, with morning stiffness.")

R("Rheumatology",
  "Scleroderma renal crisis is treated with ACE inhibitors.",
  "Continue them even if kidney function worsens.",
  "High-dose glucocorticoids raise the risk of scleroderma renal crisis.",
  "Avoid prednisone doses above 15 mg a day when you can.",
  "Anti-centromere antibodies are associated with diffuse cutaneous systemic sclerosis.",
  "Anti-centromere antibodies are associated with limited cutaneous disease (CREST). Anti-Scl-70 and anti-RNA polymerase III are linked to diffuse disease.")

R("Rheumatology",
  "Statin-associated necrotizing myopathy is linked to anti-HMGCR antibodies and continues after the statin is stopped.",
  "It needs immunosuppression.",
  "Inclusion body myositis classically weakens the finger flexors and quadriceps.",
  "It affects older men most often.",
  "Inclusion body myositis responds well to glucocorticoids.",
  "Inclusion body myositis responds poorly to immunosuppression.")

# ---------------- Neurology ----------------
R("Neurology",
  "Campylobacter jejuni is a classic trigger of Guillain-Barré syndrome.",
  "It is linked to the axonal form and a worse prognosis.",
  "The Miller Fisher variant is associated with anti-GQ1b antibodies.",
  "Ophthalmoplegia, ataxia and areflexia.",
  "Glucocorticoids shorten recovery in Guillain-Barré syndrome.",
  "Glucocorticoids do not help in GBS. IVIG or plasma exchange are the treatments.")

R("Neurology",
  "Placing an ice pack on the eyelid can improve ptosis in myasthenia gravis.",
  "Cold improves neuromuscular transmission.",
  "Aminoglycosides and IV magnesium can worsen myasthenia gravis.",
  "So can fluoroquinolones and beta-blockers.",
  "Most patients with MuSK-antibody myasthenia gravis have a thymoma.",
  "Thymoma is linked to AChR-antibody myasthenia. MuSK myasthenia is rarely linked to thymoma.")

R("Neurology",
  "Lateral medullary (Wallenberg) syndrome causes loss of pain and temperature on the same side of the face and the opposite side of the body.",
  "Hoarseness, dysphagia, vertigo and hiccups are common.",
  "Wallenberg syndrome is usually caused by vertebral artery or PICA occlusion.",
  "Vertebral artery dissection is a common cause in younger patients.",
  "Wallenberg syndrome classically causes Horner syndrome on the side opposite the lesion.",
  "Horner syndrome is on the same side as the lesion.")

R("Neurology",
  "Idiopathic intracranial hypertension is associated with vitamin A and tetracycline antibiotics.",
  "Weight loss and acetazolamide are first-line.",
  "Acetazolamide is used to treat idiopathic intracranial hypertension.",
  "It lowers CSF production.",
  "In idiopathic intracranial hypertension, MRI typically shows enlarged ventricles.",
  "Ventricles are normal or small. MRI may show an empty sella and flattened posterior globes.")

R("Neurology",
  "Normal pressure hydrocephalus causes gait trouble, cognitive decline and urinary incontinence.",
  "Gait improvement after large-volume CSF removal predicts shunt response.",
  "In NPH, gait problems usually come first and are the most prominent symptom.",
  "A shuffling, 'magnetic' gait.",
  "Lumbar puncture in normal pressure hydrocephalus typically shows a high opening pressure.",
  "Opening pressure is normal or high-normal in NPH, hence the name.")

R("Neurology",
  "In Wernicke encephalopathy, thiamine should be given before glucose.",
  "Glucose can use up the remaining thiamine.",
  "Only a minority of patients with Wernicke encephalopathy have the full triad of confusion, ataxia and ophthalmoplegia.",
  "So keep a low threshold for treating.",
  "Korsakoff syndrome mainly impairs memories from long ago while the ability to learn new information stays intact.",
  "Korsakoff syndrome mainly causes anterograde amnesia (trouble forming new memories), often with confabulation.")

R("Neurology",
  "Phenytoin can cause gingival hyperplasia.",
  "It also causes hirsutism and coarse facial features.",
  "Valproate can cause hyperammonemia even when liver tests are normal.",
  "Carnitine may help.",
  "Carbamazepine's risk of Stevens-Johnson syndrome is linked to HLA-B*57:01.",
  "Carbamazepine SJS/TEN is linked to HLA-B*15:02, especially in people of Asian descent. HLA-B*57:01 is the abacavir allele.")

R("Neurology",
  "Essential tremor often improves with small amounts of alcohol.",
  "It is an action tremor of the hands and head.",
  "Drug-induced parkinsonism is typically symmetric.",
  "Parkinson disease usually starts on one side.",
  "The resting tremor of Parkinson disease typically gets worse with purposeful movement.",
  "The resting tremor of Parkinson disease typically lessens or stops with movement.")

# ---------------- Dermatology & allergy ----------------
R("Dermatology",
  "Pyoderma gangrenosum can worsen after debridement because of pathergy.",
  "Avoid surgical debridement and treat the underlying cause.",
  "Erythema nodosum is part of Löfgren syndrome in sarcoidosis.",
  "Löfgren: erythema nodosum, hilar adenopathy and ankle arthritis. Good prognosis.",
  "Necrobiosis lipoidica is most associated with hypothyroidism.",
  "Necrobiosis lipoidica is most associated with diabetes mellitus.")

R("Dermatology",
  "Sudden widespread acanthosis nigricans in an adult can signal gastric adenocarcinoma.",
  "Malignant acanthosis nigricans often involves the mucosa and palms.",
  "The Leser-Trélat sign is a sudden eruption of many seborrheic keratoses that can signal cancer.",
  "Usually GI adenocarcinoma.",
  "Necrolytic migratory erythema is a paraneoplastic rash of insulinoma.",
  "Necrolytic migratory erythema is the rash of glucagonoma.")

R("Allergy & Immunology",
  "Hereditary angioedema attacks respond poorly to antihistamines and glucocorticoids.",
  "Use C1 inhibitor, icatibant or ecallantide.",
  "ACE inhibitor angioedema is bradykinin-mediated.",
  "It can start years after the drug was started.",
  "In hereditary angioedema, C4 is typically normal between attacks.",
  "C4 is low in hereditary angioedema, even between attacks, so it is the best screening test.")

R("Allergy & Immunology",
  "DRESS usually starts 2 to 8 weeks after a new drug is begun.",
  "Fever, rash, eosinophilia and organ involvement, often the liver.",
  "Allopurinol hypersensitivity, including DRESS and SJS/TEN, is linked to HLA-B*58:01.",
  "Screening is advised for some high-risk populations.",
  "Stevens-Johnson syndrome is defined by skin detachment over more than 30% of the body surface area.",
  "SJS is under 10% detachment. TEN is over 30%. In between is SJS/TEN overlap.")

# ---------------- General medicine, prevention & biostatistics ----------------
R("General Medicine",
  "The USPSTF recommends a one-time ultrasound for abdominal aortic aneurysm in men 65 to 75 who have ever smoked.",
  "Ever smoked means 100 or more cigarettes in a lifetime.",
  "Annual low-dose CT lung cancer screening is recommended for adults 50 to 80 with a 20 pack-year history who smoke now or quit within 15 years.",
  "USPSTF 2021 criteria.",
  "The USPSTF recommends starting colorectal cancer screening at age 50 for average-risk adults.",
  "Screening now starts at 45 for average-risk adults (USPSTF 2021).")

R("Biostatistics",
  "Sensitivity and specificity do not change with disease prevalence.",
  "They are properties of the test.",
  "Positive predictive value rises as disease prevalence rises.",
  "Negative predictive value falls as prevalence rises.",
  "The number needed to treat equals 1 divided by the relative risk reduction.",
  "NNT is 1 divided by the absolute risk reduction.")

R("Biostatistics",
  "Lead-time bias makes survival look longer because the disease is found earlier, even if death comes at the same time.",
  "Compare mortality, not survival from diagnosis.",
  "Length-time bias happens because screening tends to find slower-growing disease.",
  "Fast-growing disease appears between screens.",
  "Increasing a study's sample size raises the risk of a type II error.",
  "A larger sample increases power and lowers the risk of a type II (false-negative) error.")

R("General Medicine",
  "Diphenhydramine is on the Beers list of drugs to avoid in older adults.",
  "Strongly anticholinergic drugs raise the risk of delirium and falls.",
  "Hypoactive delirium is common in older adults and carries a worse prognosis.",
  "It is easily missed.",
  "Routine antipsychotic prophylaxis lowers delirium and mortality in hospitalized older adults.",
  "Prophylactic antipsychotics do not lower delirium or mortality. Non-drug measures do help prevent it.")

R("General Medicine",
  "The recombinant zoster vaccine can be given to immunocompromised adults.",
  "It is not a live vaccine.",
  "Live vaccines are contraindicated in pregnancy.",
  "For example MMR and varicella.",
  "The live attenuated influenza vaccine is preferred for adults over 65.",
  "The live intranasal vaccine is only for ages 2 to 49. Adults 65 and older should get a high-dose, adjuvanted or recombinant vaccine.")

R("Pharmacology",
  "Clarithromycin can raise simvastatin levels and cause rhabdomyolysis.",
  "Clarithromycin is a strong CYP3A4 inhibitor.",
  "Grapefruit juice inhibits CYP3A4 in the intestine.",
  "It raises levels of drugs such as simvastatin and some calcium channel blockers.",
  "Starting rifampin increases the effect of warfarin.",
  "Rifampin is a strong inducer that speeds warfarin metabolism and lowers the INR.")

R("Psychiatry",
  "Clozapine can cause agranulocytosis and myocarditis.",
  "Neutrophil counts are monitored, especially in the first months.",
  "Olanzapine is among the antipsychotics most likely to cause weight gain.",
  "Along with clozapine.",
  "Lithium is a classic cause of SIADH.",
  "Lithium causes nephrogenic diabetes insipidus.")

R("General Medicine",
  "Pregnancy normally causes a mild respiratory alkalosis.",
  "Progesterone stimulates breathing.",
  "Bromocriptine has been studied as an add-on treatment for peripartum cardiomyopathy.",
  "It blocks prolactin, whose cleaved form may harm the heart.",
  "ACE inhibitors are considered safe in the second and third trimesters of pregnancy.",
  "ACE inhibitors are fetotoxic in the second and third trimesters (kidney failure, oligohydramnios) and are avoided throughout pregnancy.")

R("Infectious Disease",
  "Cat bites become infected more often than dog bites.",
  "Cat teeth make deep puncture wounds.",
  "Amoxicillin-clavulanate is first-line prophylaxis after high-risk dog or cat bites.",
  "It covers Pasteurella, anaerobes, streptococci and staphylococci.",
  "Rabies post-exposure prophylaxis for a previously unvaccinated person is rabies vaccine alone, without immune globulin.",
  "An unvaccinated person needs both rabies immune globulin and vaccine. A previously vaccinated person gets vaccine alone.")
