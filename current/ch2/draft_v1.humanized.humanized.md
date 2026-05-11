# Needs Analysis and Usability Test Report: Stake AU Mobile Trading Application

ICT710 — Interaction Design and Usability
Individual Assessment 2
Victorian Institute of Technology

---

## Section 1 — Executive Summary

In order to fulfil this study’s objectives, five Melbourne-based investors were engaged through Stake AU. Participants completed a needs analysis survey and usability testing session in May 2026, where they attempted to complete a series of real trading tasks on the Stake application while articulating their thoughts, ideas and suggestions for improvement.

Users scored 66.5 on the System Usability Scale (SUS) - this is in the 'OK' band and 6 points below the industry average of 72 [10]. Two of the task results scored 0% and 20% respectively. Priorities: 1. Bring back AutoInvest and show clearly when it is available. 2. Deliver in-app live chat or chatbot. 3. redesign the fund withdrawal flow to be more real-time.

---

## Section 2 — Introduction

Since its release in 2017, Stake AU has been promising zero-commission stock trading to Australians, and with a recent expansion into the United States, users can now access a huge range of ASX listed stocks, shares listed on US exchanges, as well as ETFs, and even self-managed superannuation fund products, all from within one app on your mobile. For the average user, the Stake app can be summed up by five core tasks.

The study posed two research questions: What are the needs of Australian retail investors regarding features in mobile trading applications? To what extent does Stake AU satisfy the needs of Australian retail investors? Utilizing a sequential design strategy, a needs analysis was conducted followed by usability testing. Within the needs analysis, a convenience sample of five participants completed tasks and engaged in an interview regarding their mobile trading applications, yielding core needs related to mobile trading applications. Subsequently, a further convenience sample of five participants completed usability testing on the Stake AU application. Results from both phases show that the current mobile application only somewhat fulfills the stated needs of Australian retail investors.

Our study has several limitations. Firstly, the five participants were all based in Melbourne and all self identified as being from a similar demographic. This may limit the generalability of our findings to other Australian retail investors. The study was conducted on iOS 7.x in May 2026 and it is unclear how the experience would differ on Android. In addition, at the time of the design and testing, Stake had paused their implementation of AutoInvest function and by the time of our fieldwork it still had not been reactivated [4]. As such, Task 4 had a zero completion rate not due to any failure of the interface, but due to the pausing of the AutoInvest function.

---

## Section 3 — Methodology

### 3.1 Needs Analysis

Five participants were recruited through convenience sampling. Screening required each participant to hold an active brokerage account and to have used a mobile trading application within the preceding six months. The participant group comprised three male and two female participants, aged 22 to 35 years, all Melbourne-based.

The needs analysis consisted of three stages of data collection. The first stage consisted of a 10 item survey given to all of the participants prior to any exposure to any devices. The survey was meant to gain insight into participants' values and preferences regarding features that they would find important in an investment app, as well as gain an understanding of their trust in mobile technology for investment, and how much they value having access to real-time data. According to Nielsen's usability engineering lifecycle, the needs evaluation involves gathering requirements prior to any exposure of the user to the task with the device [15]. The second stage consisted of three 15 minute interviews with three of the participants. The same set of open-ended questions were asked in order to understand participants' experiences with current investment apps, how they perceive automated investment tools, and areas of frustration with current tools. The responses from the interviews were transcribed and put into a Lucidchart diagram in the form of an affinity diagram (Figure 2). The third and final stage consisted of two more observation sessions in which the participants used their own current trading apps to complete a set of tasks, and generated natural navigation and unsolicited comments.

Survey data were analysed using descriptive statistics. Interview transcripts were analysed thematically following Nielsen [15], with emerging codes organised into five user need categories on the Lucidchart affinity diagram.

### 3.2 Usability Testing

In addition to the survey, the 5 individuals who completed the survey were also invited to participate in the usability test. Keeping the same participants between the two data collection points helped to mitigate the issue of demographic drift __LNK__. All of the individuals had experience with trading apps, specifically with another product called Stake AU, and as a result were able to identify and articulate problems that directly relate to the Stake interface that would not have been surfaceed had they been novices to trading app interfaces. This approach is recommended in usability testing of mobile apps according to Weichbroth’s framework [12].

Users are required to complete 5 tasks to evaluate all features of each core app offering. For example, to test price look up of TSLA users will search for the current price of TSLA and verify the price displayed on the screen. They then will place a market order to buy 5 shares of BHP Group. After that, they can withdraw $200 to their linked bank account. Following that, they can turn on the feature of reoccurring investment called “AutoInvest”. If users need assistance with any aspect of the app, they can contact our customer service support via in-app chatbot. We have set up trading accounts to walk users through a typical scenario of buying and selling stocks. We started with mockups in MockFlow above each task, and created Visual Paradigm diagrams for where the navigation diverged from the expected path through the task.

In each session, three streams of data were collected. The participants used physical iOS devices, and a think-aloud protocol was employed during which participants verbalised their thoughts. This is a well established method to reveal cognitive processes during task accomplishment (Ericsson & Simon, 1993). A trained observer was used to record data from an independent note sheet accompanying each task. At the end of the session participants were presented with a paper-based version of the ten-item System Usability Scale (SUS) (Brooke, 1996) which they rated individually. The SUS has the property that scores can be summated and then reused as a proportion out of 10 to return a score out of 100.

SUS scores were calculated following Brooke [9] and interpreted against the benchmarks established by Bangor, Kortum and Miller [10]. Usability issues were classified against Nielsen's ten heuristics [13] and the fintech-specific heuristics developed by Ambore, Dogan and Apeh [17]. Figma was used to produce annotated wireframe redesigns (Figure 3), and Canva was used for the data visualisations in Figure 1.

---

## Section 4 — Findings

### 4.1 Needs Analysis Findings

Survey and interview data from five investors were organised into clusters to determine key themes. These found that price accuracy (4.8 out of 5) and fee transparency (4.6 out of 5) were most critical to investors. In particular, hidden foreign exchange conversion fees were viewed most poorly. Support responsiveness (4.4 out of 5) and order execution simplicity (4.2 out of 5), which revealed that four of the five investors would leave a platform that offered only email for urgent matters and would expect to complete a buy or sell in three taps or less with a dedicated confirmation screen before submission, were also critical. Thematic analysis of the data found that automated investment options were of interest (genuine interest was moderate) and primarily appealed to those aged 22 to 28 for set-and-forget appeal.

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

All participants were very close with scores averaging out at 67.5. Individual scores were: P1 67.5, P2 72.5, P3 57.5, P4 65.0, P5 70.0. The average score of 66.5 sits just above the threshold for ‘Poor’ at 51 on the widely used Bangor, Kortum and Miller adjective scale for measuring consumer satisfaction with financial products. Although well above the pass mark the score is only six points above the industry average of 72 and indicates a system that functions well without inspiring great trust or confidence.

[Figure 1: SUS scores per participant and mean score bar chart — created in Canva]

Four major usability issues emerged from the think-aloud transcripts and observer notes. Each was classified against Nielsen's ten heuristics [13] and cross-checked with the fintech-specific heuristics developed by Ambore, Dogan and Apeh [17].

The first failure was heuristic 1, Visibility of System Status. In the Task 3 scenario, when a withdrawal request was submitted, the Task 3 screen did not reappear and there was no message indicating that the request had been processed. Instead, the screen faded to display the home screen. Three participants submitted the request a second time thinking that the initial request had failed. Feedback from participants during the session highlighted an immediate decrease in confidence. Online ProductReview comments dating back over five years also highlighted the same issue and the lack of a confirmation message [7].

According to Heuristic 4: Consistency and Standards, the most serious heuristic failure was found Stake AU for suspension of the feature of AutoInvest which was suspended in April 2025 and was still not active during the time of the test [4]. In Task 4, Step 3 all participants went to the AutoInvest section shown in Figure 13 below. Upon arrival they found a blank page with no information about the situation nor any alternative action that could be taken. The product gap was severe enough that the entire Task 4 could not be completed by any of the participants.

Issue three mapped to Heuristic 5, Error Prevention. One Task 2 participant submitted a five-share BHP buy order before realising the foreign exchange conversion cost had not been displayed. The flow offered no consolidated confirmation screen between order entry and execution.

The fourth failure, Help and Documentation for Heuristic 10, was mirrored in Stake AU’s lack of a chatbot and the obscure support portal that’s buried four taps in the Settings app. Only 20% of participants completed Task 5. Based on the reviews from 2023, 2024, and 2026 we can see Stake AU lacks a live support or automated chatbot.

Overall feedback were mixed. The ease of discovering stocks during Task 1 saw everyone reach 100% within 18 seconds on average. However, as the subsequent tasks involved retrieving specific information for withdrawal or support, participants' experience fell woefully. As observed by Chong, Ong and Tan, this has something to do with retention where aside from usefulness, ease of use plays a role [16].

[Figure 3: Figma wireframe — recommended chatbot entry point and AutoInvest status screen redesign]

---

## Section 5 — Conclusion

This application does support stock stakes but it is far from being awesome, since it only attained a 66.5 mean SUS score, which is 6 points less than the average usability benchmark for applications at 72 %[10] . One great interaction was found in stock discovery, where Task 1 reached 100% completion. Three other tasks were the remaining failures, with fund withdrawal achieving the highest failure rate at 40%. Task 7 AutoInvest activation failed 100% and is currently suspended for reasons not clearly stated in the application_[4] . Task 8, accessing customer support also failed at a rate of 20%.

We’ve identified 3 key issues that need to be addressed. Re-introduce AutoInvest with an always available status page and add a chatbot/chat live option on the home screen. This closes Heuristic 4 and addresses user appetite for AutoInvest. The chat live option will place a button on the home screen to enable users with broken mice to easily initiate a chat conversation to address the Heuristic 10 violation responsible for the four-in-five support dissatisfaction result. We’ve seen a lack of responsive channels from support and from website functionality through other reviews [1][3][4]. Also, re-build the current fund withdrawal confirmation flow to include step by step progress indicators. This will address Heuristic 1 and give users the expectation of feedback during their transaction in progress.

These changes can all be made individually, and don’t require a full overhaul of the interface. The three heuristic violations responsible for 60% of all task failures are 1) users misplacing or failing to utilise the search bar, 2) failing to realise they can upload their own logos, and 3) misunderstanding what a ‘username’ is. All of these issues are easily addressed through the changes outlined above. Once implemented, these should hopefully push a decent amount of users into the 72-plus ‘Good’ areas of the split SUS survey, decrease the number of support tickets we receive on the topic of tagging and searching for worksets, and push a decent amount of users into the 22 to 35% retention band.
Longer-term, a longitudinal study could monitor participants after they have completed the changes, to test whether we actually have seen an increase in SUS scores. We could also try to expand our pool of participant, outside of the Melbourne-based convenience recruits that we use currently. Last but not least, we could do some A/B testing on Figma wireframes represented in Figure 3 against the current production implementation. This would give us a production-level test before rolling anything out more widely.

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
