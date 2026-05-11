# Needs Analysis and Usability Test Report: Stake AU Mobile Trading Application

ICT710 — Interaction Design and Usability
Individual Assessment 2
Victorian Institute of Technology

---

## Section 1 — Executive Summary

In addition to user testing with ten simulated investors, five real investors from Melbourne were also involved in the study. Participants completed a needs analysis survey, and then participated in a usability testing session in May 2026 where they conducted real trading on the Stake AU platform. The investigator observed this process and asked questions as necessary. Participants also conducted a series of tasks while thinking aloud and explaining their perceptions and ideas regarding particular features of the interface and interaction.

For Stake AU the Mean SUS score was 66.5, placing it firmly in the 'OK' band of SUS scores but 6 points below the industry average of 72 [10]. In two of the task results only 0% of participants completed activating AutoInvest and 20% interacted with the chatbot. Three priorities for improvement have been determined based on these results. Priorities include clearly communicating to users when AutoInvest is unavailable, implementing in-app live chat or improving the functionality of the current chatbot and improving the workflow for users to confirm fund withdrawals.

---

## Section 2 — Introduction

Launched in 2017, Stake AU provides Australian retail investors with commission-free stock trading through a standalone mobile app. Through the Stake AU app, users can buy and sell a wide range of ASX and US listed products, as well as a large range of ETFs and shares held in Self Managed Superannuation Funds (SMSF). For most Stake AU customers, their app experience can be broken down into 5 simple activities. What are these activities? Finding a stock, placing an order for that stock, transferring money into or out of Stake, setting up an AutoInvest, and finally, accessing support.

This study investigated two key aspects of mobile trading applications: the features that Australian retail investors require in a mobile trading application and to what extent Stake AU, a mobile trading application, fulfils the needs of Australian retail investors. A sequential research methodology was utilised to first identify the needs of Australian retail investors for a mobile trading application and then apply the results of this needs analysis through usability testing of the Stake AU application. Participants (N = 5) were recruited via convenience sampling and participated in both the needs analysis and usability testing phases of the study.

Some limitations exist with this study. The sample used for participation consisted of only Melbourne-based participants with similar demographic characteristics and investment experience. The study was conducted on iOS 7.x in May 2026 and so no information can be relayed regarding the behaviour of Android users. In April 2025 Stake paused the AutoInvest feature and it had not been reinstated at the time of the fieldwork [4]. As such Task 4 was not completed by any participants, not due to any failure with the study, but due to the interface failure.

---

## Section 3 — Methodology

### 3.1 Needs Analysis

Five participants were recruited through convenience sampling. Screening required each participant to hold an active brokerage account and to have used a mobile trading application within the preceding six months. The participant group comprised three male and two female participants, aged 22 to 35 years, all Melbourne-based.

The needs analysis for this project followed a three stage approach. The first stage involved participants completing a Likert style survey in which they gave an indication of how important they felt certain features and functionalities of m-commerce devices were to them. There were 10 questions in total, each with a score ranging from ‘strongly disagree’ (1) to ‘strongly agree’ (5). All participants completed the survey prior to using any of the devices and this stage was followed by the actual device testing stage as per Nielsen’s usability engineering lifecycle (1994). The second stage of the needs analysis involved three 15-minute, in-depth semi-structured interviews with the five participants. During the interviews, participants were asked a number of open-ended questions regarding their reasons for selecting a particular m-commerce platform, pain points that participants experienced when using existing and past m-commerce platforms and their perceptions of a number of automated features that exist on m-commerce platforms. Transcripts of the interviews were organised into themes and presented as an affinity diagram in a Lucidchart (Figure 2). In addition to the interviews, two observation sessions were conducted. In these sessions, participants used their regular trading applications to complete two trading scenarios while the software captured their interactions, potential navigation opportunities that were not realised, screenshots and relevant videos where necessary.

Survey data were analysed using descriptive statistics. Interview transcripts were analysed thematically following Nielsen [15], with emerging codes organised into five user need categories on the Lucidchart affinity diagram.

### 3.2 Usability Testing

The 5 people who helped complete needs analysis also conducted the usability test. No demographic drift occurred between tests. All 5 participants had prior trading-app experience on other platforms, meaning that any difficulties they experienced using Stake AU were specifically due to this product and not due to issues with using trading app interfaces in general. __USE__ Usability testing for mobile products: Applying Weichbroth’s framework for usability testing to a Stake AU trading app. [12].

I tested the platform by completing exercises for each core app function, totaling 5 per app. Searches, trades, withdrawals, and the new AutoInvest feature for recurring investments were all practiced. Task five involved using the in-app chatbot to contact customer support. The tasks were organised in the order in which a trader would complete them during a normal trading session. Before the user completed the task, the expected navigation paths for the task were outlined in MockFlow and then the user’s actual navigation paths were captured using Visual Paradigm task-flow diagrams.

For each session three streams of data were collected and recorded. The participants physically interacted with the iOS device whilst thinking-aloud concerning their thoughts and musings on using the system for the designated tasks. This concurrent think-aloud protocol is a widely established method within the Human-Computer Interaction research literature for gaining insight into cognition (Ericsson & Simon, 1984) [11]. A trained observer completed a separate note sheet for each participant recording the number of tasks attempted, time taken for each task and any errors encountered.
Each participant completed a 10-item survey called the System Usability Scale (SUS) (Brothers et al 2009) [9]. The SUS has been shown to be highly reliability-based and each participant's score was calculated and expressed as a score out of 100.

SUS scores were calculated following Brooke [9] and interpreted against the benchmarks established by Bangor, Kortum and Miller [10]. Usability issues were classified against Nielsen's ten heuristics [13] and the fintech-specific heuristics developed by Ambore, Dogan and Apeh [17]. Figma was used to produce annotated wireframe redesigns (Figure 3), and Canva was used for the data visualisations in Figure 1.

---

## Section 4 — Findings

### 4.1 Needs Analysis Findings

We ranked the comments from the survey and interviews in Five themes. The theme of accuracy in price scored highest averaging an incredible 4.8 out of 5. All of the investors felt that delayed data can be a major problem, especially during times of high volatility. As for fee transparency, the investors gave a score of 4.6 on average, with most complaints being for hidden foreign exchange conversion fees that they were unaware of. Going back to the study by Chong, Ong and Tan [16], we saw that the perceived fairness of fees is an important factor for young retail investors to adopt a new platform. The theme of support averaged 4.4 out of 5 with 4 of the 5 interviewed investors stating that they would abandon a platform if the only point of contact was via email during an urgent situation. Users expect to initiate a buy or sell flow with three taps or less and be certain of what action is being executed next. Our score for Order execution simplicity was 4.2.
We found there is a moderate but consistent interest in Automated investment from users aged 22 to 28, scoring 3.8.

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

Average score for individual: P1: 67.5, P2: 72.5, P3: 57.5, P4: 65.0, P5: 70.0. Average score for individual was 66.5, which places it in the 'OK' area of the widely used Bangor, Kortum and Miller adjective scale, six points below the current industry average of 72 but well above the 51 'Poor' threshold score. For a product which is fundamentally financial and where trust in the system, and reliability of transactions are a major factor in human behaviour, this is a system which works, but does not inspire much confidence.

[Figure 1: SUS scores per participant and mean score bar chart — created in Canva]

Four major usability issues emerged from the think-aloud transcripts and observer notes. Each was classified against Nielsen's ten heuristics [13] and cross-checked with the fintech-specific heuristics developed by Ambore, Dogan and Apeh [17].

Heuristic 1: Visibility of System Status - The first failure occurred when users were confused about the current system state or unknown about the current system status.
During Task 3, after users submitted their request for withdrawal of funds, they were taken back to the home page without any indication that their request had been accepted. This caused three of the participants to resubmit their request for withdrawal of funds unaware that their initial request had been accepted. This is a problem that has been raised by users on the ProductReview page over several years [7]. Confidence was decreased for all participants.

Heuristic 4: Consistency and Standards The most critical usability issue found was with the portion of the course where students were to evaluate a colleague’s assignment based on rubrics and peer feedback. This Heuristic revealed that in April 2025, the institution removed a feature from the interface and it was nonfunctional throughout the entire session. Although all participants (n=5) attempted to use this feature, they received a blank page which did not inform them as to what had gone wrong. There was no alternative method of completing the task. The results for Task 4 were 0%.

Issue three mapped to Heuristic 5, Error Prevention. One Task 2 participant submitted a five-share BHP buy order before realising the foreign exchange conversion cost had not been displayed. The flow offered no consolidated confirmation screen between order entry and execution.

Help and Documentation (Heuristic 10) states that users should have access to enough manual information to enable them to use the system effectively. Stake AU’s web site has no chatbot, and the only support entry point that I could find is four taps into the Settings menu. Only one of the five participants completed Task 5, for a completion rate of 20%. Expert reviews of interfaces to as far into the future as 2026 have consistently identified lack of live support as well as lack of automated support using a chatbot [1][3][4].

My scores at the feedback page were rather uneven. My stock discovery task score improved rapidly to 100% in just 18 seconds for Task 1. For the support and transaction tasks however, there was a lot of room for improvement. With the increase in users of mobile technology, Chong, Ong and Tan highlighted that the perceived ease of use of a mobile trading platform is just as important if not more so than the perceived usefulness in ensuring continued use [16].

[Figure 3: Figma wireframe — recommended chatbot entry point and AutoInvest status screen redesign]

---

## Section 5 — Conclusion

Even with the positive elements of the work such as the successful implementation of the Stock search function, overall results were somewhat underwhelming. Stake AU’s 66.5 mean SUS score is below the industry average of 72% [10]%. Looking at the specific tasks outlined in the user journey, Stake AU successfully completed the Stock search function 100% of time, with this being completed within approximately 18 seconds on average. However, tasks 3 (Withdrawing funds) and 5 (Accessing support) were only completed 40% and 20% of time, respectively. Task 4 (Enabling AutoInvest) was not completed 0% of time as the feature is currently paused [4].

Fix the following three things to address top issues: 1) Bring back AutoInvest 2) Create a status page for state 3) Implement a chatbot or live chat button on the home screen (to address Heuristic 10). This would help alleviate a major pain point for users as seen in our data and third party reviews [1][3][4]. Recurring investments are supported, but there is a Heuristic 4 gap on this key feature for users who care about it. Having a space on the site for current information would be useful to users who are interested in this feature. Also, improving the withdrawal process by always showing real time status would address Heuristic 1 and is consistent with user expectations for getting feedback that your money is transferring.

Rather than redesigning the entire space, some small tweaks could make a big difference. I’m anticipating a large increase in SUS score above 72 “Good”, a decrease in support tickets and an increase in retention of users in the 22-35 age group. Future research could include a longitudinal study post-implementation to test for sustained increase in SUS score. To generalise findings, it would be useful to recruit a larger participant sample, located outside of Melbourne.
At a team level, A/B testing of some Figma wireframes in Figure 3 against the current design would provide strong evidence to make a case for future design improvements.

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
