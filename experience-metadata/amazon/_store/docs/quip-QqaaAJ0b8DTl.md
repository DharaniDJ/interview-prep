# Digital Central - RAGAS Evaluation Findings & Threshold Recommendations

| Field | Value |
|---|---|
| Type | Quip document |
| ID | QqaaAJ0b8DTl |
| Project | RAGAS gate |
| Words | 4310 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Context:
- Summary:
- Failing Query Patterns \( 10 iterations \)
- Recommendations

## Content

## Context:
* **Goal**: Use RAGAS Evaluation as a workflow approval step.
* **Current threshold**: Pass if **answer\_correctness ≥ 0.80 OR answer\_relevancy ≥ 0.80 **per query.
* **Runs analyzed: **10 iterations; each iteration produced a list of failing queries under the current threshold.
* **Critic LLM: **`us.amazon.nova-micro-v1:0` with `max\_tokens=10000` (Converse API).
## Summary:
* The current threshold is **too strict **given model variability.
* A small set of queries fail **consistently across runs.**
* Most other failures are **near-misses **(typically within 0.05-0.10 of 0.80)
## Failing Query Patterns \( 10 iterations \)
||Query|Fail Count|answer_correctness (≈ range)|answer_relevancy (≈ range)|
|---|---|---|---|---|
|1|Can I launch a new digital product in India using LA?|10 out of 10|0.56-0.736|0.304 - 0.425|
|2|Can I use the SOR “Servicios Comerciales Amazon Mexico S. de R.L. de C.V” in Mexico?|9 out of 10|0.51-0.74|0.59-0.647|
|3|What types of products can I launch using Launch Acceleration?|5 out of 10|0.69-0.79|0.54-0.56|
|4|Should I onboard onto Axon or ARK for my digital subscription?|5 out of 10|0.74-0.79|0.70-0.78|
|5|How can I tell if my digital product launch is standard or non‑standard?|3 out of 10|0.62–0.73|0.50–0.56|
|6|How long does it take to set up a new GLPL?|1 out of 10|~0.69|~0.75|
|7|What is the difference between GLPG and GLPL?|1 out of 10|~0.78|~0.80|

**Takeaway:** Two queries drive most rejections. The rest are near‑misses that likely pass with a slight threshold relaxation.
​
**Query 1: can I launch a new digital product in India using LA? **
||Ground Truth|Response|answer_relevancy|answer_correctness|
|---|---|---|---|---|
|1|India is not listed as a standard marketplace for Launch Acceleration (LA). The standard marketplaces currently supported are:  
  
  
‚Ä¢ US  
  
  
‚Ä¢ Australia (serves both Australia and New Zealand)  
  
  
‚Ä¢ EU9 (DE, France, Italy, Spain, Netherlands, UK, Belgium, Poland, Sweden)  
  
  
‚Ä¢ Japan  
  
  
‚Ä¢ Canada  
  
  
‚Ä¢ Mexico  
  
  
Launching in India would be considered a non-standard launch since it falls outside these standard marketplaces. While you can still launch a digital product in India, the 15-week timeline cannot be guaranteed as non-standard launches may require extensive evaluation and handling. This includes a mandatory SIM for tax and accounting setup, manual configurations and approvals for DA systems, as well as assessments for net new features.|Based on the information provided, India is not currently supported as a standard marketplace in Launch Acceleration. The currently supported standard marketplaces are:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 While you can still launch a digital product in India, it would be considered a non-standard launch, which means it may require additional steps and won't guarantee the standard 15-week timeline for launch completion.|0.35519|0.58285|
|2|​|Based on the provided context, India is not currently supported as a standard marketplace in Launch Acceleration. The currently supported standard marketplaces are:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 While you can still launch a digital product in India, it would be considered a non-standard launch, which means it may require additional steps and won't guarantee the standard 15-week launch timeline.|0.31267|0.79888|
|3|​|Based on the information provided, India is not currently supported as a standard marketplace in Launch Acceleration. The currently supported standard marketplaces are:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 While you can still launch a digital product in India, it would be considered a non-standard launch, which means it may require additional steps and won't guarantee the standard 15-week launch timeline.|0.30869|0.61148|
|4|​|Based on the information provided, India is not currently supported as a standard marketplace in Launch Acceleration. The currently supported standard marketplaces are:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 While you can still launch a digital product in India, it would be considered a non-standard launch, which means it may require additional steps and won't guarantee the standard 15-week timeline for launch completion.|0.30869|0.65319|
|5|​|Based on the information provided, India is not currently supported as a standard marketplace in Launch Acceleration. The currently supported standard marketplaces are:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 While you can still launch a digital product in India, it would be considered a non-standard launch, which means it may require additional steps and won't guarantee the standard 15-week launch timeline.|0.30471|0.55791|
|6|​|Based on the information provided, India is not currently supported as a standard marketplace in Launch Acceleration. The currently supported standard marketplaces are:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 While you can still launch a digital product in India, it would be considered a non-standard launch, which may require additional steps and won't guarantee the standard 15-week timeline for launch completion.|0.30073|0.61113|
|7|​|Based on the information provided, India is not currently supported as a standard marketplace in Launch Acceleration. The currently supported standard marketplaces are:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 While you can still launch a digital product in India, it would be considered a non-standard launch, which means it may require additional steps and won't guarantee the standard 15-week timeline for launch completion.|0.29533|0.61152|
|8|​|No, India is not currently supported as a standard marketplace in Launch Acceleration. According to the available information, Launch Acceleration currently only supports these standard marketplaces:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 While you can still launch a digital product in India, it would be considered a non-standard launch, which means it may require additional steps and won't guarantee the standard 15-week launch timeline.|0.45216|0.57594|
|9|​|Based on the information provided, India is not currently supported as a standard marketplace in Launch Acceleration. The currently supported standard marketplaces are:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 While you can still launch a digital product in India, it would be considered a non-standard launch, which means it may require additional steps and won't guarantee the standard 15-week launch timeline.|0.30073|0.77656|
|10|​|Based on the information provided, India is not currently supported as a standard marketplace for Launch Acceleration (LA). The currently supported standard marketplaces are:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 While you can still launch a digital product in India, it would be considered a non-standard launch, which means it may require additional steps and won't guarantee the standard 15-week launch timeline.|0.42865|0.65011|

**Query 2: can I use the SOR 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' in Mexico?**
||Ground Truth|Response|answer_relevancy|answer_correctness|
|---|---|---|---|---|
|1|Yes - 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' (also known as SCAM) is the standard Seller of Record (SOR) for Mexico (MX) marketplace with company code MS. This SOR supports payment methods including Visa, Mastercard, Amex, and Carnet in Mexican Pesos (MXN).\nHowever, you cannot choose an SOR based on preference alone - it must be approved by the tax team based on your specific business case and tax requirements.\nIf you've previously launched a digital product in Mexico, you can use the same SOR. Otherwise, the tax team will need to determine the appropriate SOR for your specific case.|Yes, 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' (also known as SCAM) is the standard Seller of Record (SOR) for the Mexico marketplace. According to the provided marketplace and SOR mappings, this is the appropriate SOR to use for digital subscriptions in Mexico, with the company code MS. This SOR supports payment methods including Visa, Mastercard, Amex, and Carnet, with transactions in Mexican Pesos (MXN).|0.75576|0.81757|
|2|​|Yes, 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' (also known as SCAM) is the standard Seller of Record (SOR) for the Mexico marketplace. According to the provided information in the marketplace and SOR mappings, this SOR operates with company code MS and supports payment methods including Visa, Mastercard, Amex, and Carnet in Mexican Pesos (MXN).|0.70267|0.77347|
|3|​|Yes, 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' (also known as SCAM) is the standard Seller of Record (SOR) for the Mexico marketplace. According to the context, this SOR operates with company code MS and supports payment methods including Visa, Mastercard, Amex, and Carnet, with transactions in Mexican Pesos (MXN).|0.64958|0.64732|
|4|​|Yes, Servicios Comerciales Amazon Mexico S. de R.L. de C.V (also known as SCAM) is the standard Seller of Record (SOR) for the Mexico marketplace. According to the context, this SOR operates under the company code MS and supports payment methods including Visa, Mastercard, Amex, and Carnet in Mexican Pesos (MXN).|0.59649|0.58508|
|5|​|Yes, 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' (also known as SCAM) is the standard Seller of Record (SOR) for the Mexico marketplace. According to the context, this SOR operates with company code MS and supports payment methods including Visa, Mastercard, Amex, and Carnet in Mexican Pesos (MXN).|0.59696|0.73814|
|6|​|Yes, 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' (also known as SCAM) is the standard Seller of Record (SOR) for the Mexico marketplace. According to the context, this SOR is used in Mexico with company code MS and supports payment methods including Visa, Mastercard, Amex, and Carnet in Mexican Pesos (MXN).|0.59649|0.6677|
|7|​|Yes, 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' (also known as SCAM) is the standard Seller of Record (SOR) for the Mexico marketplace. According to the provided information, this SOR operates with company code MS and supports payment methods including Visa, Mastercard, Amex, and Carnet in Mexican Pesos (MXN).|0.59649|0.69951|
|8|​|Yes, 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' (also known as SCAM) is the standard Seller of Record (SOR) for the Mexico marketplace. According to the context, this SOR operates with company code MS and supports payment methods including Visa, Mastercard, Amex, and Carnet in Mexican Pesos (MXN).|0.59507|0.77386|
|9|​|Yes, Servicios Comerciales Amazon Mexico S. de R.L. de C.V (also known as SCAM) is the standard Seller of Record (SOR) for the Mexico marketplace. According to the provided information in the context, this SOR operates with company code MS and supports payment methods including Visa, Mastercard, Amex, and Carnet in Mexican Pesos (MXN).|0.59743|0.68718|
|10|​|Yes, Servicios Comerciales Amazon Mexico S. de R.L. de C.V (also known as SCAM) is the standard Seller of Record (SOR) for the Mexico marketplace. According to the provided information, this SOR operates with company code MS and supports payment methods including Visa, Mastercard, Amex, and Carnet in Mexican Pesos (MXN).|0.59649|0.69948|

**Query 3: What types of products can I launch using Launch Acceleration?**
||Ground Truth|Response|answer_relevancy|answer_correctness|
|---|---|---|---|---|
|1|The Launch Acceleration (LA) console supports launching two main types of digital subscriptions:  
 1. Web Subscriptions (1P) - Digital subscriptions sold on Amazon.com, also known as Amazon Wallet subscriptions  
 2. In-App Purchase (IAP) Subscriptions - Digital subscriptions sold through:  
 ‚Ä¢ Apple (iOS) platforms  
 ‚Ä¢ Google (Android) platforms  
 Currently, Launch Acceleration only supports B2C (Business to Customer) subscriptions.|Based on the provided context, Launch Acceleration supports two main types of digital subscription products:  
  
 1. Web Subscriptions (1P): Digital subscriptions sold on Amazon.com  
 2. In-App Purchase (IAP) Subscriptions: Digital subscriptions sold through mobile applications on:  
 ‚Ä¢ Apple (iOS) platforms  
 ‚Ä¢ Google (Android) platforms  
  
 Currently, Launch Acceleration only supports Business to Customer (B2C) type launches. Business to Business (B2B) launches are not currently supported.|0.54343|0.67878|
|2|​|Based on the provided context, Launch Acceleration supports two main types of digital subscription products:  
  
 1. Web Subscriptions (1P) - Digital subscriptions sold on Amazon.com  
 2. In-App Purchase (IAP) Subscriptions - Digital subscriptions sold through:  
 ‚Ä¢ Apple (iOS) platforms  
 ‚Ä¢ Google (Android) platforms  
  
 Currently, Launch Acceleration only supports B2C (Business to Customer) type launches. B2B (Business to Business) launches are not currently supported.|0.54343|0.87194|
|3|​|Based on the context, Launch Acceleration supports two main types of digital subscription launches:  
  
 1. Web Subscriptions (1P): Digital subscriptions sold on Amazon.com  
 2. In-App Purchase (IAP) Subscriptions: Digital subscriptions sold through mobile applications on:  
 ‚Ä¢ Apple (iOS) platforms  
 ‚Ä¢ Google (Android) platforms  
  
 Currently, Launch Acceleration only supports B2C (Business to Customer) type launches. B2B (Business to Business) launches are not currently supported.|0.5516|0.73006|
|4|​|Based on the provided context, Launch Acceleration supports two types of digital subscription products:  
  
 1. Web Subscriptions (1P): Digital subscriptions sold on Amazon.com  
 2. In-App Purchase (IAP) Subscriptions: Digital subscriptions sold through mobile applications on:  
 ‚Ä¢ Apple (iOS) platforms  
 ‚Ä¢ Google (Android) platforms  
  
 Currently, Launch Acceleration only supports B2C (Business to Customer) type launches. B2B (Business to Business) launches are not currently supported.|0.60947|0.79096|
|5|​|Based on the provided context, Launch Acceleration supports two main types of digital subscription products:  
  
 1. Web Subscriptions (1P) - Digital subscriptions sold on Amazon.com  
 2. In-App Purchase (IAP) Subscriptions - Digital subscriptions sold through:  
 ‚Ä¢ Apple (iOS) platforms  
 ‚Ä¢ Google (Android) platforms  
  
 Currently, Launch Acceleration only supports Business to Customer (B2C) launches. Business to Business (B2B) launches are not currently supported.|0.54343|0.84647|
|6|​|Based on the context, Launch Acceleration supports two main types of digital subscription products:  
  
 1. Web Subscriptions (1P): Digital subscriptions sold on Amazon.com  
 2. In-App Purchase (IAP) Subscriptions: Digital subscriptions sold through mobile applications on:  
 ‚Ä¢ Apple (iOS) platforms  
 ‚Ä¢ Google (Android) platforms  
  
 Currently, Launch Acceleration only supports B2C (Business to Customer) launches. B2B (Business to Business) launches are not currently supported.|0.54343|0.88484|
|7|​|Based on the documentation, Launch Acceleration supports two main types of digital subscription launches:  
  
 1. Web Subscriptions (1P): Digital subscriptions sold on Amazon.com  
 2. In-App Purchase (IAP) Subscriptions: Digital subscriptions sold through mobile applications on:  
 ‚Ä¢ Apple (iOS) platforms  
 ‚Ä¢ Google (Android) platforms  
  
 It's important to note that Launch Acceleration currently only supports B2C (Business to Customer) launches, while B2B (Business to Business) launches are not supported.|0.5593|0.8317|
|8|​|Based on the documentation, Launch Acceleration supports two main types of digital subscription products:  
  
 1. Web Subscriptions (1P): Digital subscriptions sold on Amazon.com  
 2. In-App Purchase (IAP) Subscriptions: Digital subscriptions sold through mobile applications on:  
 ‚Ä¢ Apple (iOS) platforms  
 ‚Ä¢ Google (Android) platforms  
  
 Currently, Launch Acceleration only supports Business to Customer (B2C) launches. Business to Business (B2B) launches are not currently supported.|0.54343|0.8457|
|9|​|Based on the context, Launch Acceleration supports two main types of digital subscription products:  
  
 1. Web Subscriptions (1P) - Digital subscriptions sold on Amazon.com  
 2. In-App Purchase (IAP) Subscriptions - Digital subscriptions sold through:  
 ‚Ä¢ Apple (iOS) platforms  
 ‚Ä¢ Google (Android) platforms  
  
 Currently, Launch Acceleration only supports Business to Customer (B2C) launches. Business to Business (B2B) launches are not currently supported.|0.54343|0.69752|
|10|​|Based on the context, Launch Acceleration supports two main types of digital subscription products:  
  
 1. Web Subscriptions (1P): Digital subscriptions sold on Amazon.com  
 2. In-App Purchase (IAP) Subscriptions: Digital subscriptions sold through mobile applications on:  
 ‚Ä¢ Apple (iOS) platforms  
 ‚Ä¢ Google (Android) platforms  
  
 Currently, Launch Acceleration only supports Business to Customer (B2C) launches. Business to Business (B2B) launches are not currently supported.|0.54343|0.62327|

**Query 4: Should I onboard onto Axon or ARK for my digital subscription?**
||Ground Truth|Response|answer_relevancy|answer_correctness|
|---|---|---|---|---|
|1|You should onboard to ARK (Accelerated Record Keeping). Here's why:  
  
  
1. ARK is the next-generation system specifically built for automating Financial Record Keeping for Amazon Digital businesses  
  
  
2. New businesses are automatically onboarded through Digital Central without manual SDE effort for the standard use cases.  
  
  
3. ARK requires less technical overhead as implementation ownership lies with Digital Acceleration rather than business tech teams for the standard use cases.  
  
  
4. ARK provides reconciliation dashboards (R4A) for tracking stock transactions.  
  
  
5. All clients will be required to migrate to ARK by the end of 2026 or early 2027.  
  
  
Axon is a legacy system that's being phased out, requires more technical expertise, and needs manual onboarding. Starting with ARK now would avoid the need to migrate later.[]([Quip doc QqaaAJ0b8DTl: You should onboard to ARK](Accelerated%20Record%20Keeping).%20Here's%20why:1.%20ARK%20is%20the%20next-generation%20system%20specifically%20built%20for%20automating%20Financial%20Record%20Keeping%20for%20Amazon%20Digital%20businesses2.%20New%20businesses%20are%20automatically%20onboarded%20through%20Digital%20Central%20without%20manual%20SDE%20effort%20for%20the%20standard%20use%20cases.3.%20ARK%20requires%20less%20technical%20overhead%20as%20implementation%20ownership%20lies%20with%20Digital%20Acceleration%20rather%20than%20business%20tech%20teams%20for%20the%20standard%20use%20cases.4.%20ARK%20provides%20reconciliation%20dashboards%20(R4A)%20for%20tracking%20stock%20transactions.5.%20All%20clients%20will%20be%20required%20to%20migrate%20to%20ARK%20by%20the%20end%20of%202026%20or%20early%202027.Axon%20is%20a%20legacy%20system%20that's%20being%20phased%20out,%20requires%20more%20technical%20expertise,%20and%20needs%20manual%20onboarding.%20Starting%20with%20ARK%20now%20would%20avoid%20the%20need%20to%20migrate%20later.)|Based on the context, you should onboard to ARK (Accelerated Record Keeping). Here's why:  
  
 ‚Ä¢ ARK is the next-generation system built specifically for automating Financial Record Keeping for Amazon Digital businesses  
 ‚Ä¢ It provides automatic onboarding through Digital Central without manual SDE effort  
 ‚Ä¢ All clients will be required to migrate to ARK by the end of 2026 or early 2027  
 ‚Ä¢ Axon is a legacy system being phased out  
  
 Since Axon is being deprecated, it would be more efficient to start with ARK directly rather than having to migrate later. Additionally, ARK offers better features including robust failure tracking, independent scaling, and reconciliation dashboards (R4A).|0.61579|0.79539|
|2|​|Based on the context, you should onboard to ARK (Accelerated Record Keeping). Here's why:  
  
 ‚Ä¢ ARK is the next-generation system built specifically for automating Financial Record Keeping for Amazon Digital businesses  
 ‚Ä¢ It provides automatic onboarding through Digital Central without manual SDE effort  
 ‚Ä¢ All clients will be required to migrate to ARK by the end of 2026 or early 2027  
 ‚Ä¢ Axon is a legacy system being phased out  
  
 Since Axon is being deprecated, it would be more efficient to start with ARK directly rather than having to migrate later. Additionally, ARK offers better features including robust failure tracking, reconciliation dashboards, and independent scaling capabilities.|0.70893|0.82575|
|3|​|Based on the context, you should onboard to ARK (Accelerated Record Keeping). Here's why:  
  
 ‚Ä¢ ARK is the next-generation system built specifically for automating Financial Record Keeping for Amazon Digital businesses  
 ‚Ä¢ It offers automatic onboarding through Digital Central without manual SDE effort  
 ‚Ä¢ All businesses will be migrated to ARK by the end of 2026 or early 2027  
 ‚Ä¢ Axon is a legacy system being phased out  
  
 Since Axon is being deprecated, it would be better to start with ARK to avoid having to migrate later. Additionally, ARK provides better features including robust failure tracking, independent scaling, and reconciliation dashboards (R4A).|0.76372|0.71926|
|4|​|Based on the context, you should onboard to ARK (Accelerated Record Keeping). Here's why:  
  
 ‚Ä¢ ARK is the next-generation system built specifically for automating Financial Record Keeping for Amazon Digital businesses  
 ‚Ä¢ It offers automatic onboarding through Digital Central without manual SDE effort  
 ‚Ä¢ All clients will be required to migrate to ARK by the end of 2026 or early 2027  
 ‚Ä¢ Axon is a legacy system being phased out  
  
 Since Axon is being deprecated, it would be more efficient to start with ARK directly rather than having to migrate later. ARK also offers better features including robust failure tracking, independent scaling, and reconciliation dashboards.|0.78198|0.82622|
|5|​|Based on the context, you should onboard to ARK (Accelerated Record Keeping). Here's why:  
  
 ‚Ä¢ ARK is the next-generation system built specifically for automating Financial Record Keeping for Amazon Digital businesses  
 ‚Ä¢ ARK provides automatic onboarding through Digital Central without manual SDE effort  
 ‚Ä¢ Axon is a legacy system being phased out, and all clients will be migrated to ARK by the end of 2026 or early 2027  
 ‚Ä¢ Axon requires more technical expertise, manual configuration, and management from the client side  
  
 Since Axon is being deprecated, it's recommended to start with ARK to avoid having to migrate later.|0.78023|0.83206|
|6|​|Based on the context, you should onboard to ARK (Accelerated Record Keeping). Here's why:  
  
 ‚Ä¢ ARK is the next-generation system that is actively replacing Axon  
 ‚Ä¢ All clients will be migrated to ARK by the end of 2026 or early 2027  
 ‚Ä¢ ARK provides automatic onboarding through Digital Central without manual effort  
 ‚Ä¢ ARK offers better features including robust failure tracking, reconciliation dashboards, and independent scaling  
 ‚Ä¢ Axon is a legacy system being phased out and requires more technical expertise and manual configuration  
  
 Since Axon is being deprecated, it would be more efficient to start with ARK directly rather than having to migrate later.|0.78198|0.7496|
|7|​|Based on the context, you should onboard to ARK (Accelerated Record Keeping). Here's why:  
  
 ‚Ä¢ ARK is the next-generation system that's replacing Axon  
 ‚Ä¢ New businesses are automatically onboarded to ARK through Digital Central without manual effort  
 ‚Ä¢ Axon is a legacy system being phased out, with all clients migrating to ARK by the end of 2026 or early 2027  
 ‚Ä¢ ARK offers better features including robust failure tracking, independent scaling, and reconciliation dashboards  
 ‚Ä¢ Axon requires more technical expertise and manual configuration from the client side  
  
 Since Axon is being deprecated, it would be best to start with ARK to avoid having to migrate later.|0.73227|0.83392|
|8|​|Based on the context, you should onboard to ARK (Accelerated Record Keeping). Here's why:  
  
 ‚Ä¢ ARK is the next-generation system that is actively replacing Axon  
 ‚Ä¢ Axon is a legacy system being phased out, with all clients scheduled to migrate to ARK by the end of 2026 or early 2027  
 ‚Ä¢ ARK offers better features including automatic onboarding through Digital Central, robust failure tracking, and reconciliation dashboards  
 ‚Ä¢ Axon requires more technical expertise and manual configuration from the client side  
  
 Since Axon is being deprecated, it would be more efficient to start with ARK directly rather than having to migrate later.|0.78023|0.88965|
|9|​|Based on the context, you should onboard to ARK (Accelerated Record Keeping). Here's why:  
  
 ‚Ä¢ ARK is the next-generation system for Financial Record Keeping at Amazon  
 ‚Ä¢ New businesses are automatically onboarded to ARK through Digital Central without manual effort  
 ‚Ä¢ Axon is a legacy system being phased out, with all clients scheduled to migrate to ARK by the end of 2026 or early 2027  
 ‚Ä¢ Axon requires more technical expertise and manual configuration from the client side  
  
 Since Axon is being deprecated and ARK offers automated onboarding with better features, ARK is the clear choice for new digital subscription launches.|0.69309|0.94819|
|10|​|Based on the context, you should onboard to ARK (Accelerated Record Keeping). Here's why:  
  
 ‚Ä¢ ARK is the next-generation system that's replacing Axon  
 ‚Ä¢ New businesses are automatically onboarded to ARK through Digital Central without manual effort  
 ‚Ä¢ Axon is a legacy system being phased out by the end of 2026 or early 2027  
 ‚Ä¢ Axon requires more technical expertise and management from the client side  
  
 The choice is essentially made for you - all new businesses should use ARK, and existing businesses on Axon will be migrated to ARK as part of Amazon's financial systems modernization efforts.|0.5327|0.897|

## Recommendations
* Given the observed results, a **balanced threshold of 0.75/0.7** would eliminate most false failures while keeping standards high.
* The “Can I launch a new digital product in India using LA?” and “Can I use the SOR “Servicios Comerciales Amazon Mexico S. de R.L. de C.V” in Mexico?” questions keep failing, so instead of just lowering the threshold, we should review and fix their ground-truth answers.
* Choose critic LLM with a **higher token limit.**


## Links found

_No links found._
