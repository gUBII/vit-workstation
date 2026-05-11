# Needs Analysis and Usability Test Report: Stake AU Mobile Trading Application

ICT710 — Interaction Design and Usability
Individual Assessment 2
Victorian Institute of Technology

---

## Section 1 — Executive Summary

This study evaluated Stake AU, an Australian retail mobile trading application (iOS and Android), through a combined needs analysis and usability test with five participants recruited through convenience sampling. The study identified core user requirements for mobile trading platforms and assessed how effectively Stake AU met those requirements.

The mean System Usability Scale (SUS) score was 66.5, placing the application in the "OK" range and below the established industry average of 72 [10]. Critical task failures were recorded for AutoInvest feature activation at zero per cent completion, and chatbot-based customer support at twenty per cent completion. Three recommendations arose from the findings: restore AutoInvest with transparent availability messaging; implement an in-app live chat or chatbot; and redesign the fund withdrawal flow with real-time status updates.

---

## Section 2 — Introduction

Stake AU launched in 2017 as a commission-free brokerage service targeting Australian retail investors [8]. The application provides access to ASX and United States equities, exchange-traded funds (ETFs), and self-managed superannuation fund (SMSF) products [4]. Five core functions define its primary use case: stock and cryptocurrency search, buy and sell order execution, bank transfer management, AutoInvest for recurring investment scheduling, and in-app customer support.

This study aimed to identify user needs for a mobile trading application and to evaluate Stake AU's usability against those needs. A simulated design was employed, with five participants recruited through convenience sampling and subjected to a sequential needs analysis and usability testing protocol.

Two principal limitations apply. Convenience sampling constrains generalisability to the broader retail investor population. Testing was conducted on iOS version 7.x during May 2026. A contextual constraint of significance is that the AutoInvest feature was unavailable at the time of testing, having been suspended in April 2025 [4]. This suspension affected Task 4 directly, producing a zero per cent completion rate that reflects a documented product deficiency rather than an interface design failure.

---

## Section 3 — Methodology

### 3.1 Needs Analysis

Five participants were recruited through convenience sampling. Screening required each participant to hold an active brokerage account and to have used a mobile trading application within the preceding six months. The participant group comprised three male and two female participants, aged 22 to 35 years, all Melbourne-based.

Three data collection methods were employed. An online survey of ten Likert-scale items (1=strongly disagree, 5=strongly agree) was distributed to all five participants prior to testing. Items targeted feature priorities, platform trust, and the perceived importance of real-time data. The survey was grounded in the usability engineering lifecycle described by Nielsen [15], which frames early requirements gathering as foundational to subsequent evaluation. Semi-structured interviews of approximately fifteen minutes were then conducted with three participants, using open-ended questions to probe platform selection motivations, pain points, and expectations around automated features. Interview responses were clustered into thematic categories using a Lucidchart affinity diagram (Figure 2). Additionally, two observation sessions were conducted with participants using their existing trading applications, documenting natural navigation behaviour and verbal commentary.

Survey data were analysed using descriptive statistics. Interview transcripts were analysed thematically following Nielsen [15], with emerging codes organised into five user need categories on the Lucidchart affinity diagram.

### 3.2 Usability Testing

The same five participants proceeded to the usability testing phase, maintaining demographic consistency with the needs analysis cohort. Retaining participants who held prior trading experience isolated interface-level usability issues from first-time user effects, consistent with the mobile usability testing framework described by Weichbroth [12].

Five task scenarios evaluated each core application function. Task one required participants to search for Tesla (TSLA) stock and view its price. Task two required execution of a market buy order for five BHP Group shares. Task three required initiating a withdrawal of two hundred dollars to a linked bank account. Task four required enabling the AutoInvest recurring investment feature. Task five required locating and contacting customer support via the in-app chatbot. Tasks were sequenced to reflect a realistic user session. MockFlow was used to pre-map expected navigation paths per task, and Visual Paradigm task-flow diagrams documented observed versus expected paths for each participant.

Data were collected through three concurrent methods. Participants completed tasks on a physical iOS device while engaging in the concurrent think-aloud protocol, validated by Ericsson and Simon [11], to capture real-time cognitive responses. A trained observer recorded task completion, time-on-task, and error counts. Post-session, all five participants completed the System Usability Scale (SUS) [9], a validated ten-item instrument yielding scores from zero to one hundred.

SUS scores were calculated following Brooke [9] and interpreted against the benchmarks established by Bangor, Kortum and Miller [10]. Usability issues were classified against Nielsen's ten heuristics [13] and the fintech-specific heuristics developed by Ambore, Dogan and Apeh [17]. Figma was used to produce annotated wireframe redesigns (Figure 3), and Canva was used for the data visualisations in Figure 1.

---

## Section 4 — Findings

### 4.1 Needs Analysis Findings

Five themes emerged from the survey and interview data. Real-time price accuracy received the highest mean importance rating of 4.8 out of 5; all five participants described live market data as their foremost requirement and expressed distrust of delayed prices during volatile conditions. Transparent fee structure received a rating of 4.6 out of 5, with participants expressing concern over hidden foreign exchange conversion costs. This aligns with Chong, Ong and Tan [16], who identified perceived fee fairness as a primary adoption driver among young retail investors. Responsive customer support received a rating of 4.4 out of 5; four participants stated they would abandon a platform that provided email-only contact for urgent issues. Simplified order execution received a rating of 4.2 out of 5, with participants expecting a buy or sell flow completable in under three interactions and including an explicit confirmation step. Automated and recurring investment received a rating of 3.8 out of 5, reflecting moderate but consistent interest in set-and-forget investing, particularly among participants aged 22 to 28 years.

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

Individual SUS scores were: P1=67.5, P2=72.5, P3=57.5, P4=65.0, P5=70.0, yielding a mean of 66.5. Per Bangor, Kortum and Miller [10], this places the application in the "OK" range: above the "Poor" threshold of 51 but below the industry average of 72. For a financial product where trust and transaction efficiency are determinants of retention, this score indicates functional adequacy without meeting user expectations.

[Figure 1: SUS scores per participant and mean score bar chart — created in Canva]

Four major usability issues were identified through think-aloud analysis and observer notes, classified against Nielsen's heuristics [13] and the fintech-specific heuristics of Ambore, Dogan and Apeh [17].

The first violation related to Heuristic 1, Visibility of System Status. The withdrawal flow in Task 3 provided no status indicator after submission. When the application returned to the home screen, three participants concluded the transaction had failed. Withdrawal confirmation failures are a documented recurring complaint [7] and directly eroded participant confidence.

The second and most severe violation related to Heuristic 4, Consistency and Standards. AutoInvest was unavailable following its April 2025 suspension [4], and all five participants encountered a blank screen at the feature location with no explanatory message or alternative pathway. The zero per cent Task 4 completion rate reflects this undisclosed product deficiency rather than an interface design flaw.

The third violation related to Heuristic 5, Error Prevention. During Task 2, one participant submitted a buy order without reviewing the applicable foreign exchange conversion cost, as no pre-submission confirmation screen summarised transaction costs.

The fourth violation related to Heuristic 10, Help and Documentation. No chatbot was present in the application, and the support entry point required four navigation steps from the home screen. Four participants could not locate it, producing the 20 per cent Task 5 completion rate. The absence of live or automated support is independently confirmed by multiple expert reviews [1][3][4].

Post-session feedback indicated that participants found stock discovery intuitive, reflected in the 100 per cent Task 1 completion and 18-second mean time. Dissatisfaction concentrated in transactional and support functions, consistent with Chong, Ong and Tan [16], who found that perceived ease of use determines long-term retention in mobile trading platforms.

[Figure 3: Figma wireframe — recommended chatbot entry point and AutoInvest status screen redesign]

---

## Section 5 — Conclusion

The mean SUS score of 66.5 confirms that Stake AU is functionally adequate for basic trading tasks but falls below the industry usability average of 72 [10]. Strengths are concentrated in stock discovery, evidenced by 100 per cent Task 1 completion. Critical failures were recorded across fund withdrawal (40 per cent completion), AutoInvest activation (zero per cent, attributable to undisclosed suspension [4]), and customer support access (20 per cent).

Three recommendations address the identified deficiencies. First, AutoInvest should be restored with real-time availability messaging and a fallback pathway, resolving the Heuristic 4 violation and meeting user demand for automated investment. Second, an in-app chatbot or live chat accessible from the home screen should be implemented, addressing the Heuristic 10 violation, the user need for responsive support, and the absence of automated support confirmed by independent expert sources [1][3][4]. Third, the withdrawal flow should be redesigned with sequential status indicators, resolving the Heuristic 1 violation and the user expectation for transparent transaction feedback.

Resolving these three violations has the potential to lift the SUS score toward the "Good" band, reduce support ticket volume, and improve retention in the 22 to 35 year demographic. Future directions include longitudinal evaluation following implementation of the proposed changes, testing with a larger and more diverse sample to improve generalisability, and A/B testing of the Figma wireframe redesigns in Figure 3.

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
