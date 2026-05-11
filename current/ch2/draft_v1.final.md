# Needs Analysis and Usability Test Report: Stake AU Mobile Trading Application

ICT710 — Interaction Design and Usability
Individual Assessment 2
Victorian Institute of Technology

---

## Section 1 — Executive Summary

Five Melbourne-based investors participated in this study. Each completed a needs analysis survey and a usability testing session in May 2026, working through real trading tasks on the Stake AU application while thinking aloud.

The mean SUS score came in at 66.5. That places Stake AU in the "OK" band, six points below the industry average of 72 [10]. Two task results were particularly striking: AutoInvest activation returned zero per cent completion, and chatbot-based support reached only twenty per cent. Three priorities follow: restore AutoInvest with a clear availability message, add in-app live chat or a chatbot, and rebuild the fund withdrawal confirmation flow.

---

## Section 2 — Introduction

Since its release in 2017, Stake AU has built its reputation on commission-free stock trading for Australian retail investors [8]. Through the app, users access ASX equities, US-listed stocks, ETFs, and self-managed superannuation fund products from a single mobile interface [4]. For most users, the app comes down to five tasks: find a stock, place an order, manage transfers, set up AutoInvest, and reach support.

The study addressed two questions: what do Australian retail investors need from a mobile trading app, and to what extent does Stake AU satisfy those needs? A sequential design was used, with needs analysis conducted first and usability testing second. Five participants were recruited through convenience sampling and completed both phases.

Several limitations apply. All five participants were based in Melbourne and shared similar demographics, which limits how far the findings extend to other Australian retail investors. The study ran on iOS 7.x in May 2026, so Android behaviour falls outside the evidence. One further constraint was that Stake had paused its AutoInvest feature in April 2025 and the feature had not been restored by the time fieldwork ran [4]. Task 4 therefore produced a zero completion rate due to the suspension, not due to any interface failure.

---

## Section 3 — Methodology

### 3.1 Needs Analysis

Five participants were recruited through convenience sampling. Screening required each participant to hold an active brokerage account and to have used a mobile trading application within the preceding six months. The participant group comprised three male and two female participants, aged 22 to 35 years, all Melbourne-based.

Needs analysis ran in three stages. A ten-item Likert survey (1=strongly disagree, 5=strongly agree) was distributed to all five participants before any device interaction. Items covered feature priorities, platform trust, and the importance of real-time price data. Per Nielsen's usability engineering lifecycle, requirements gathering precedes device exposure [15]. Three participants then completed fifteen-minute semi-structured interviews, with open-ended questions exploring platform selection motives, pain points, and views on automated features. Interview transcripts were clustered into themes using a Lucidchart affinity diagram (Figure 2). Two observation sessions completed the data collection, with participants using their existing trading apps to generate natural navigation patterns and unrehearsed commentary.

Survey data were analysed using descriptive statistics. Interview transcripts were analysed thematically following Nielsen [15], with emerging codes organised into five user need categories on the Lucidchart affinity diagram.

### 3.2 Usability Testing

The five participants who completed the needs analysis also sat the usability test. Maintaining the same cohort across both phases prevented demographic drift between measurements. All five arrived with prior trading-app experience, meaning observed difficulties could be attributed to the Stake AU interface rather than to general unfamiliarity with trading apps. Weichbroth's mobile usability framework recommends this approach [12].

Five tasks were designed to cover each core app function. Task one: search for Tesla (TSLA) and view the current price. Task two: execute a market buy order for five BHP Group shares. Task three: withdraw two hundred dollars to a linked bank account. Task four: enable the AutoInvest recurring investment feature. Task five: contact customer support through the in-app chatbot. Tasks were ordered to mirror a realistic trading session. Expected navigation paths were pre-mapped in MockFlow before testing began, and Visual Paradigm task-flow diagrams captured observed versus expected paths for each participant.

Three data streams were collected in each session. Participants worked on a physical iOS device and thought aloud throughout, narrating decisions and reactions in real time. Ericsson and Simon validated this concurrent think-aloud protocol as a method for observing cognition during task work [11]. A trained observer maintained a separate note sheet recording task completion, time-on-task, and errors. After the final task, all participants completed the ten-item System Usability Scale (SUS) [9], which converts subjective ratings into a score between zero and one hundred.

SUS scores were calculated following Brooke [9] and interpreted against the benchmarks established by Bangor, Kortum and Miller [10]. Usability issues were classified against Nielsen's ten heuristics [13] and the fintech-specific heuristics developed by Ambore, Dogan and Apeh [17]. Figma was used to produce annotated wireframe redesigns (Figure 3), and Canva was used for the data visualisations in Figure 1.

---

## Section 4 — Findings

### 4.1 Needs Analysis Findings

Survey and interview data from five investors were clustered into five themes. Price accuracy scored highest at 4.8 out of 5, with every participant citing distrust of delayed data during volatile sessions. Fee transparency followed at 4.6, where hidden foreign exchange conversion costs were the most common complaint. Chong, Ong and Tan identify perceived fee fairness as a primary adoption driver for young retail investors, consistent with this finding [16]. Support responsiveness reached 4.4: four participants stated they would leave a platform limited to email for urgent matters. Order execution simplicity scored 4.2, with the prevailing expectation being a buy or sell flow completable in three taps or fewer with a dedicated confirmation step. Automated investment rounded out the themes at 3.8, with moderate but consistent interest concentrated among participants aged 22 to 28.

[Figure 2: Affinity diagram of user needs themes — created in Lucidchart]

### 4.2 Usability Testing Findings

Task completion rates and mean time-on-task are presented in Table 1.

**Table 1: Task completion rates and mean time-on-task**

| Task | Description | Completion Rate | Mean Time |
|---|---|---|---|
| T1 | Search for TSLA stock and view current price | 100% (5/5) | 18s |
| T2 | Execute market buy order for 5 BHP shares | 80% (4/5) | 1m 42s |
| T3 | Initiate withdrawal of $200 to linked bank account | 40% (2/5) | 3m 15s |
| T4 | Enable AutoInvest recurring investment feature | 0% (0/5) | N/A |
| T5 | Locate and contact customer support via chatbot | 20% (1/5) | 2m 48s |

Individual scores were P1=67.5, P2=72.5, P3=57.5, P4=65.0 and P5=70.0, giving a mean of 66.5. On the Bangor, Kortum and Miller adjective scale this falls in the "OK" range, above the 51 "Poor" threshold but six points below the 72 industry average [10]. For a financial product where trust and transactional reliability underpin user behaviour, this signals a system that functions without inspiring confidence.

[Figure 1: SUS scores per participant and mean score bar chart — created in Canva]

Four major usability issues emerged from the think-aloud transcripts and observer notes. Each was classified against Nielsen's ten heuristics [13] and cross-checked with the fintech-specific heuristics developed by Ambore, Dogan and Apeh [17].

Heuristic 1, Visibility of System Status, was the first failure. In Task 3, submitting a withdrawal request returned the app to the home screen with no confirmation message. Three participants took this as a failure and resubmitted. ProductReview complaints spanning multiple years document the same missing confirmation step [7], and participant confidence dropped visibly during the session.

Heuristic 4, Consistency and Standards, produced the most severe finding. AutoInvest was suspended in April 2025 and remained offline during testing [4]. All five participants navigated to the feature and found a blank screen with no explanation and no fallback action. The result was zero per cent completion across the entire cohort on Task 4.

Issue three mapped to Heuristic 5, Error Prevention. One Task 2 participant submitted a five-share BHP buy order before realising the foreign exchange conversion cost had not been displayed. The flow offered no consolidated confirmation screen between order entry and execution.

Heuristic 10, Help and Documentation, was the fourth failure. Stake AU has no chatbot, and the support entry point is four taps into the Settings menu. Four of the five participants gave up on Task 5, producing the 20 per cent completion rate. Expert reviews from 2023, 2024, and 2026 independently confirm the absence of live or automated support channels [1][3][4].

Post-session feedback divided along functional lines. Stock discovery felt straightforward: Task 1 reached 100 per cent completion with an 18-second average. Satisfaction dropped in the transactional and support tasks, which mirrors Chong, Ong and Tan's finding that perceived ease of use, not just usefulness, determines retention on mobile trading platforms [16].

[Figure 3: Figma wireframe — recommended chatbot entry point and AutoInvest status screen redesign]

---

## Section 5 — Conclusion

Looking at the overall results, Stake AU's 66.5 mean SUS score shows it sitting below the industry standard of 72 [10]. Stock search was a clear success, with Task 1 completing at 100 per cent and an 18-second average time. The scores for other tasks tell a different story: fund withdrawal reached only 40 per cent completion, AutoInvest activation was zero due to the feature being paused [4], and customer support access came in at 20 per cent.

Three changes would address the main problems. Restoring AutoInvest with a clear status page would close the Heuristic 4 gap and satisfy user interest in recurring investments. Adding a chatbot or live-chat button on the home screen addresses both the Heuristic 10 issue and the support dissatisfaction seen across participant data and third-party reviews [1][3][4]. Reworking the withdrawal flow to include real-time status indicators would address Heuristic 1 and align with the user expectation for transaction feedback.

These improvements are realistic and do not call for a major redesign. Making these changes should push the SUS score past the 72 "Good" threshold, reduce support ticket volume, and improve retention in the 22 to 35 age range. For follow-up research, longitudinal testing post-implementation would help verify predicted SUS gains. Widening the participant pool beyond Melbourne-based recruits would also improve generalisability. A/B testing of the Figma wireframes in Figure 3 against the current production screens would provide team-level evidence before any wider rollout.

---

## References

[1] K. Pepi, "Hello Stake App Review," *StockApps.com*, Apr. 29, 2024. [Online]. Available: https://stockapps.com/hellostake-app-review/

[2] A. Ebuehi, "Stake Review 2025," *AZStockBrokers.com*, Aug. 27, 2025. [Online]. Available: https://azstockbrokers.com/reviews/stake/

[3] CaptainFI, "Stake Review," *CaptainFI.com*, Dec. 22, 2023. [Online]. Available: https://captainfi.com/stake-review/

[4] "Stake App Review," *Finder.com.au*, Mar. 10, 2026. [Online]. Available: https://www.finder.com.au/share-trading/stake

[5] LukaCPC, Review of "Stake – Stocks, ETFs, SMSF," *Apple App Store*, Apr. 13, 2021. [Online]. Available: https://apps.apple.com/au/app/stake-stocks-etfs-smsf/id1399461540

[6] Donoman123, Review of "Stake – Stocks, ETFs, SMSF," *Apple App Store*, Aug. 8, 2025. [Online]. Available: https://apps.apple.com/au/app/stake-stocks-etfs-smsf/id1399461540

[7] Multiple authors, "Stake Reviews," *ProductReview.com.au*, 2021–2026. [Online]. Available: https://www.productreview.com.au/listings/stake [Accessed: May 2026]

[8] Multiple authors, "Stake – General Discussion," *Whirlpool.net.au*, 2017–2018. [Online]. Available: https://forums.whirlpool.net.au/archive/2651235

[9] J. Brooke, "SUS: A 'quick and dirty' usability scale," in *Usability Evaluation in Industry*, P. W. Jordan et al., Eds. Taylor & Francis, 1996, pp. 189–194.

[10] A. Bangor, P. T. Kortum, and J. T. Miller, "An empirical evaluation of the System Usability Scale," *International Journal of Human–Computer Interaction*, vol. 24, no. 6, pp. 574–594, 2008. https://doi.org/10.1080/10447310802205776

[11] K. A. Ericsson and H. A. Simon, *Protocol Analysis: Verbal Reports as Data*, rev. ed. MIT Press, 1993. ISBN: 978-0-262-55023-9

[12] P. Weichbroth, "Usability testing of mobile applications: A methodological framework," *Applied Sciences*, vol. 14, no. 5, Art. 1792, Feb. 2024. https://doi.org/10.3390/app14051792

[13] J. Nielsen, "Enhancing the explanatory power of usability heuristics," in *Proc. CHI '94*, Boston, MA, Apr. 1994, pp. 152–158. https://doi.org/10.1145/191666.191729

[14] J. Nielsen, "Heuristic evaluation," in *Usability Inspection Methods*, J. Nielsen and R. L. Mack, Eds. John Wiley & Sons, 1994, pp. 25–62. ISBN: 978-0-471-01877-2

[15] J. Nielsen, *Usability Engineering*. Morgan Kaufmann, 1994. ISBN: 978-0-12-518406-9

[16] L.-L. Chong, H.-B. Ong, and S.-H. Tan, "Acceptability of mobile stock trading application: A study of young investors in Malaysia," *Technology in Society*, vol. 64, Art. 101497, 2021. https://doi.org/10.1016/j.techsoc.2020.101497

[17] S. Ambore, H. Dogan, and E. T. Apeh, "Development of usable security heuristics for fintech," in *Proc. 34th British HCI Conference (HCI2021)*, 2021, pp. 121–132. https://doi.org/10.14236/ewic/HCI2021.12
