# Needs Analysis and Usability Test Report: Stake AU Mobile Trading Application

ICT710 — Interaction Design and Usability
Individual Assessment 2
Victorian Institute of Technology

---

## Section 1 — Executive Summary

Five Melbourne investors used Stake AU as part of this study. Between them, they completed a needs analysis survey and a hands-on usability test in May 2026. The goal was straightforward: find out what Australian retail investors want from a mobile brokerage, then score how well Stake AU delivers it.

Participants returned a mean System Usability Scale (SUS) score of 66.5, which sits in the "OK" band, six points below the industry average of 72 [10]. Two task results stood out. AutoInvest activation achieved zero completion. Chatbot-based support reached only twenty per cent. Three priorities follow from this evidence: bring AutoInvest back with a clear availability message, ship an in-app live chat or chatbot, and rebuild the fund withdrawal flow around real-time status indicators.

---

## Section 2 — Introduction

Stake AU has operated in Australia since 2017, built around a zero-commission promise [8]. The product offers access to ASX and United States equities, exchange-traded funds, and self-managed superannuation fund products on a single mobile interface [4]. For most users, five tasks define the app: find a stock, buy or sell it, move money in or out of the account, set up AutoInvest, and reach support when something goes wrong.

Two questions drove the study. What do Australian retail investors need from a mobile trading app, and how closely does Stake AU meet those needs? To answer both, the research followed a sequential protocol: needs analysis first, usability testing second. Convenience sampling produced five participants who completed both phases.

Several limitations are worth stating upfront. The five participants came from Melbourne and shared similar demographics, so the findings do not represent the full range of Australian retail investors. The study ran on iOS 7.x in May 2026, and Android users were not tested. AutoInvest also deserves separate mention: Stake paused the feature in April 2025 and it had not returned by the time testing ran [4]. Task 4 therefore produced a zero completion rate, not because the interface failed but because the feature was switched off.

---

## Section 3 — Methodology

### 3.1 Needs Analysis

Five participants were recruited through convenience sampling. Screening required each participant to hold an active brokerage account and to have used a mobile trading application within the preceding six months. The participant group comprised three male and two female participants, aged 22 to 35 years, all Melbourne-based.

Needs analysis ran in three stages. Every participant completed a ten-item Likert survey before touching any device. Questions covered feature priorities, trust in mobile platforms, and how much weight participants placed on real-time price data. Gathering requirements before any task exposure follows the usability engineering lifecycle as Nielsen describes it [15]. After the survey, three participants joined a fifteen-minute interview. Open-ended questions explored why they chose their current platforms, what frustrated them, and how they felt about automated investment tools. Responses were transcribed and moved into a Lucidchart affinity diagram (Figure 2), where individual observations clustered into recurring themes. Two additional observation sessions rounded out the data collection, with participants observed using their own trading apps and generating natural navigation patterns and unrehearsed commentary.

Survey data were analysed using descriptive statistics. Interview transcripts were analysed thematically following Nielsen [15], with emerging codes organised into five user need categories on the Lucidchart affinity diagram.

### 3.2 Usability Testing

The five participants who completed the survey also sat the usability test. Keeping the same group across both phases avoided demographic drift between measurements. All five arrived with prior trading-app experience, which meant observable problems could be tied to the Stake AU interface rather than to users encountering a trading app for the first time. Weichbroth's framework for mobile app evaluation recommends this approach [12].

Participants worked through five tasks, one for each core app function. First, find and check the current price of Tesla (TSLA). Second, place a market buy order for five BHP Group shares. Third, withdraw two hundred dollars to a linked bank account. Fourth, switch on the AutoInvest recurring investment feature. Fifth, reach customer support through the in-app chatbot. The sequence was intentional: it mirrors a realistic trading session, moving from orientation through execution to support-seeking. Before testing started, each task's expected path was mapped in MockFlow. Visual Paradigm diagrams then captured where actual navigation deviated from those expected routes.

Three data streams ran simultaneously in each session. Participants worked on a physical iOS device while thinking aloud throughout, narrating decisions and reactions in real time. Ericsson and Simon established the concurrent think-aloud protocol as a valid method for observing cognition during task work [11]. A trained observer running a separate note sheet recorded task completion, time-on-task, and errors. At the end of each session, participants filled out the ten-item System Usability Scale (SUS) questionnaire [9], which converts individual ratings into a score between zero and one hundred.

SUS scores were calculated following Brooke [9] and interpreted against the benchmarks established by Bangor, Kortum and Miller [10]. Usability issues were classified against Nielsen's ten heuristics [13] and the fintech-specific heuristics developed by Ambore, Dogan and Apeh [17]. Figma was used to produce annotated wireframe redesigns (Figure 3), and Canva was used for the data visualisations in Figure 1.

---

## Section 4 — Findings

### 4.1 Needs Analysis Findings

Clustering the survey and interview data produced five themes. Price accuracy ranked highest at 4.8 out of 5. Not a single participant was willing to trade on delayed data, and most described visible distrust when prices appeared to lag. Fee transparency came second at 4.6. Hidden foreign exchange conversion costs drew the most complaints, a result consistent with Chong, Ong and Tan, who found fee fairness to be a leading adoption driver among young retail investors [16]. Support responsiveness scored 4.4. Four of the five participants said they would leave a platform that offered only email for urgent matters. Order execution simplicity reached 4.2, with participants expecting to complete a buy or sell in three taps or fewer with a dedicated confirmation screen before submission. Automated investment rounded out the themes at 3.8, with interest genuine but moderate and set-and-forget appeal concentrated among participants aged 22 to 28.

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

Scores across the five participants were close: P1 returned 67.5, P2 reached 72.5, P3 scored 57.5, P4 reached 65.0, and P5 returned 70.0. The mean came out at 66.5. On the Bangor, Kortum and Miller adjective scale, that result falls in the "OK" range, above the 51 "Poor" threshold but six points below the 72 industry average [10]. For a financial product where trust and transactional reliability underpin user behaviour, this result points to a system that works without inspiring confidence.

[Figure 1: SUS scores per participant and mean score bar chart — created in Canva]

Four major usability issues emerged from the think-aloud transcripts and observer notes. Each was classified against Nielsen's ten heuristics [13] and cross-checked with the fintech-specific heuristics developed by Ambore, Dogan and Apeh [17].

Heuristic 1, Visibility of System Status, was the first failure. When Task 3 participants submitted a withdrawal, the app returned to the home screen without any confirmation message. Three participants interpreted this as an error and submitted the request a second time. ProductReview complaints spanning multiple years describe the same missing confirmation step [7]. In the session, the consequence was visible: participant confidence dropped immediately.

Heuristic 4, Consistency and Standards, produced the most serious finding. Stake AU suspended AutoInvest in April 2025 and the feature was still offline at the time of testing [4]. All five participants navigated to the AutoInvest section and found a blank screen with no explanation and no alternative action. A product gap that severe, presented without notification or workaround, caused complete Task 4 failure across every participant.

Issue three mapped to Heuristic 5, Error Prevention. One Task 2 participant submitted a five-share BHP buy order before realising the foreign exchange conversion cost had not been displayed. The flow offered no consolidated confirmation screen between order entry and execution.

Heuristic 10, Help and Documentation, was the fourth failure. Stake AU has no chatbot, and the support entry point is buried four taps deep in the Settings menu. Four participants abandoned Task 5 without completing it, producing the 20 per cent completion rate. Reviews from 2023, 2024, and 2026 all flag the same absence of live or automated support channels [1][3][4].

Verbal feedback after the session told a divided story. Participants spoke positively about stock discovery: Task 1 completed at 100 per cent with an 18-second average. The mood shifted once tasks moved into withdrawals and support, a split that Chong, Ong and Tan link directly to retention because perceived ease of use, not just usefulness, determines whether users stay on a platform [16].

[Figure 3: Figma wireframe — recommended chatbot entry point and AutoInvest status screen redesign]

---

## Section 5 — Conclusion

Stake AU works. It just does not work well enough. The 66.5 mean SUS score places the app six points below the 72 industry usability benchmark [10]. Stock discovery is the clearest strength: Task 1 returned 100 per cent completion. Three failures dominate the rest, fund withdrawal at 40 per cent, AutoInvest activation at zero per cent from an undisclosed suspension [4], and customer support access at 20 per cent.

The findings point directly to three changes. Restore AutoInvest and attach a real-time status page to the feature, which closes the Heuristic 4 gap and responds to user appetite for automated investment. Place a chatbot or live-chat button on the home screen, which resolves the Heuristic 10 violation, answers the four-in-five support dissatisfaction result, and aligns with evidence of absent responsive channels across independent reviews [1][3][4]. Rebuild the fund withdrawal confirmation flow with step-by-step status indicators, which closes the Heuristic 1 gap and answers the user expectation for visible transaction feedback.

Each of these changes is tractable. None requires a full redesign. Together they target the three heuristic violations responsible for the largest task failure rates. If implemented, the expectation is a measurable lift toward the 72-plus "Good" SUS band, a reduction in support ticket volume, and stronger retention in the 22 to 35 cohort. Looking further ahead: a longitudinal study after implementation would test whether predicted SUS gains materialise; a broader participant sample would extend generalisability beyond Melbourne convenience recruits; and A/B testing of the Figma wireframes in Figure 3 against current production screens would provide production-level evidence before committing to a full release.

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
