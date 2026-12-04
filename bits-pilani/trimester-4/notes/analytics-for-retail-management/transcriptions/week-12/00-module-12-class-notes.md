# Module 12: Managing Customer Base and Customer Value

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTING ORIENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Managing Customer Base
  - **1.** Profiling the customer base
  - **2.** Segmenting customers using conjoint analysis
  - **3.** Market segmentation using cluster analysis
- **Part B.** Lesson 2 · Customer Value
  - **4.** Customer lifetime value
  - **5.** Assessing customer value using Monte Carlo simulation
  - **6.** Customer churn analysis
CONSOLID AT ION
Module summary, by learning objective
Concept map, glossary and self-check
This module provides in-depth knowledge of customer value analysis. It describes how customer profiles can be
created and explains the use of different statistical techniques for segmenting customers. Finally, it explains the
concept of customer churn analysis.
The Introduction adds the aims and the plan. Analytical tools turn raw customer data into strategies for long-term
customer loyalty and growth: cluster analysis to segment the base, customer lifetime value to quantify worth and
Monte Carlo simulation and Markov chains to judge risk. It names seven core areas: market segmentation by
cluster analysis, the principles of customer lifetime value, different mathematical lifetime value models, value
under uncertainty with Monte Carlo simulation, lifecycle modelling with Markov chains, churn, loyalty rates and
activity and the use of these outputs in retail decisions. It lists six outcomes: to identify customer groups with
cluster-based segmentation, to apply lifetime value concepts to retail decisions, to compare quantitative ways of
estimating value, to explain how lifecycle states and transition probabilities are modelled with Markov chains, to
analyse value under uncertainty with Monte Carlo simulation and to connect segmentation, lifetime value and
churn analysis to marketing and loyalty programmes. The COD gives two module objectives, used below. The
Module Summary closes with four principles: cluster analysis groups customers by shared purchasing traits or
preferences, lifetime value estimates the net profit over the whole relationship, simulation and Markov chains
handle uncertain customer activity and recency and frequency signal whether a customer will stay active.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Understand the concepts of customer profiling, customer segmentation and customer churn.
  - **2.** Apply appropriate statistical techniques to conduct a customer segmentation and churn analysis.
Three Ideas the Module Keeps Returning To
IDEA 1 IDEA 2 IDEA 3
Know Who They Are                     Value the Whole Relationship                      Think in Probabilities
Profile the base, then group customers       A first sale shows a fraction of worth:     Replace single numbers and yes-or-no
by what they value, not only by age or     profit, loyalty and discounting decide the    labels with distributions and activity
income.                                         rest.                                     odds.
Topic Map
Topic        What it covers                                                                                 Lesson       Serves
  - **1.** The five data dimensions; the profile vector; a profile matrix; profiling against              1            LO 1
segmentation
  - **2.** Stated against revealed preference; attributes and levels; dummy variables; regression         1            LO 1, 2
for each customer; the soap demonstration
  - **3.** Preference space; Euclidean distance; centroids; the pipeline; labels and actions; the K-      1            LO 1, 2
means demonstration
  - **4.** One purchase against a relationship; the loyalty-adjusted multiplier; worked example;          2            LO 1, 2
sensitivity; acquisition and loyalty spending
  - **5.** Point estimates against distributions; the four-step loop; Markov chains; convergence;         2            LO 2
a worked decision
  - **6.** Loyalty and churn rates; recency and frequency; activity probability; expected value;          2            LO 1, 2
segment actions
Beyond the Videos
Activity                              What it involves                                                               Time
Practice quizzes                      A short quiz after each lesson video                                           2–5 mins
each
Reading 1 (Lesson 1)                  What Is Conjoint Analysis & How Can You Use It?                                15–20 mins
Reading 2 (Lesson 2)                  Customer Lifetime Value: What It Is and Why It Matters                         5–7 mins
Supplementary                         Conjoint analysis in Excel (Topic 2) and K-means cluster analysis in Excel     —
demonstrations                        (Topic 3); the Monte Carlo demonstration is still to be shared
Experiential learning lab             To be confirmed                                                                —
Discussion prompt                     Open-ended peer discussion                                                     10–15 mins
Live session                          Name to be confirmed                                                           60 mins
Key Terms and Formulas at a Glance
Customer profile                                                         Segmentation
Vector of five data dimensions.                                          Grouping similar customers.
Conjoint analysis                                                        Part-worth utility
Preferences from ranked profiles.                                        Rating points a feature adds.
Utility swing                                                            Centroid
Highest less lowest part-worth.                                          Mean profile of a cluster.
K-means                                                                  Customer lifetime value
Clusters around moving centroids.                                        Net profit over the relationship.
Loyalty rate                                                             Churn rate
Share of customers who stay.                                             One minus the loyalty rate.
Value multiplier                                                         Monte Carlo simulation
Ratio that sums the series.                                              Thousands of random-input trials.
Markov chain                                                             Activity probability
States and transition chances.                                           Chance a customer is still active.
The Formulas Worth Memorising
Result                          Formula                                                        Worked instance
Churn rate                      1 − loyalty rate                                               1 − 0.60 = 40%
Value multiplier                (1 + d) ÷ (1 + d − r)                                          1.10 ÷ 0.30 = 3.67
Lifetime value                  profit per period × multiplier                                 $300 × 3.67 = $1,100
Euclidean distance              dij = √ Σ (βik − βjk)2                                         √0.03 = 0.17
Utility swing                   highest part-worth − lowest part-worth                         2.7625 − 0 = 2.7625
Relative importance             swing ÷ total swing                                            1.3125 ÷ 6.525 = 20.11%
Min-max normalisation           (x − min) ÷ (max − min)                                        puts spend and visits on 0 to 1
Net customer value              profits earned − acquisition cost                              −50 + 40 + 35 = +$25
Expected value                  potential value × activity probability                         $500 × 80% = $400
$1,100                              42%                                 0.783                                65%
lifetime value of a                 price's share of the soap           total distance after Solver          activity probability of a
customer earning $300 a             preferences (derived)               in the K-means                       loyal customer silent for 15
year                                                                    demonstration                        weeks

## Customer Profiling

### Part A: Lesson 1 · Managing Customer Base
Profiling the Customer Base
*Topic 1 of 6 · Serves learning objective 1*
IN ONE LINE
A customer profile gathers raw data from five dimensions into one structured vector per customer, describing
who the customers are and how they behave, so that they can then be grouped into segments.

### Why This Matters
Foot traffic is rising at a scooter and vehicle-subscription retailer's flagship showroom, yet conversion rates are
falling. Sales staff pitch the same premium package to daily gig commuters and weekend luxury riders alike,
without any structured data on income, frequency or spend, so the team cannot say who its buyers really are.
Customer analytics then shows income and buying clusters that were invisible on the sales floor: high-frequency
budget buyers, selective premium purchasers and occasional luxury clients. Imagine a retail business with 10,000
active customers and treating every one the same: the same promotional discount, the same stock and the same
marketing everywhere. The result is poor conversion, wasted marketing and misplaced inventory. In reality the
customer base is heterogeneous. Some customers buy often in small amounts, others buy rarely but spend
heavily and some respond only to seasonal trends. Treating them uniformly wastes capital and hides large upside.
Customer profiling is the data-driven process of describing and analysing the customer base to reveal distinct
characteristics, buying patterns and decision drivers, instead of relying on a manager's intuition.
> *FIVED ATA DIMENSIONSANDAFOUR - CUSTOMERPROFILEM AT RIX*
Five data dimensions of a customer profile                                                             From raw logs to patterns
1 Demographic                                                                                     Customer           Age                        Income                  Visits            Spend
age, income, occupation
A and C            younger                    moderate                high              low

### 2 Psychographic
B                  middle-aged                higher                  medium            higher
values, lifestyle, brand affinity
D                  older                      highest                 low               maximum
3 Purchase behaviour
order frequency, recency, average basket size                                                                   the video's four-customer matrix tracks age, annual income, purchase
frequency (2 to 24 a year), average spend and category preference
4 Preferences
product attributes, styles, category choices                                                                      A and C form a pattern: younger, moderate income, frequent, small

### baskets, casual wear; B is a mid-spend regular; D buys rarely but
5 Response behaviour                                                                                                                    spends most per transaction
reaction to promotions, pricing and channels
profile of customer i = (di, pi, bi, xi, ri): one vector from each of
Profiling                                           Segmentation
the five feature spaces: demographic, psychographic, behaviour, preference, response              describes the whole base:                                groups customers into
attributes, behaviour,                                   actionable, similar
all five maximise predictive accuracy, but they cost differently: till and                      variance                                                  clusters
demographic data are cheap; psychographic and preference data need surveys
a profile is descriptive: it answers who the customers are and how they                      real-time platforms update each profile as customers browse and buy,
behave, and it is the input to segmentation                                      feeding recommendations, dynamic pricing and tailored offers
*Figure 1.1 The five dimensions, the profile vector, the cost trade-off, the four-customer patterns and the profiling and segmentation roles are*
the video's; the matrix values are not given beyond the patterns.

## Customer Profiling

### Building a Profile
Profiling gathers raw data from every touchpoint into an organised analytical structure. As transaction logs and
digital interactions stream in, the profile turns unstructured noise into structured variables. This descriptive base
answers who the customers are and how they deal with the business, and it is the first step for all later
segmentation and targeted strategy. A comprehensive profile uses five data dimensions. Demographic data
supplies framing variables such as age, income and occupation. Psychographic data captures underlying values,
lifestyle and brand affinity. Purchase behaviour measures actual transaction patterns, including order frequency,
recency and average basket size. Preferences identify the product attributes, styles or category choices a
customer favours. Response behaviour records how customers react to promotions, price changes and
marketing channels. Together the five give a rich, whole-customer model. Mathematically, the profile of customer i
is a set of vectors, one from each feature space: di for demographics, pi for psychographics, bi for purchase
behaviour, xi for preferences and ri for response. Collecting all five gives the best predictive accuracy, but data
collection has costs. Transactional and demographic data are cheap and easy to collect through point-of-sale
systems, whereas psychographic and preference data need active surveys and more advanced tracking, so
retailers must balance the cost of data against what the decisions need.

### Worked Example: a Profile Matrix
Take a retailer that arranges transaction logs into a structured table for four representative customers, A, B, C and
D. Five variables are tracked: age, annual income, purchase frequency, average spend and category preference.
Putting the entries into standard rows and columns brings out summary figures at once: in the video's data set the
average age is 39, the median income is ₹65,000 and purchase frequencies run from 2 to 24 transactions a year
(the table itself is not read out). Pattern extraction then looks for differences across the base by studying how the
features move together. Customers A and C form a clear pattern: younger, with moderate income, high purchase
frequency and lower average spend, favouring casual wear. Customer B is a middle-aged, higher-income buyer
with medium frequency and higher spend. Customer D stands apart: older, with the highest income, low frequency
but the greatest spend per transaction.

### Profiling against Segmentation
A common source of confusion in analytics is mistaking profiling for segmentation. Profiling is descriptive and
analytical: it looks at the whole customer base to show attributes, behaviours and the variation between
customers. Segmentation is the operational step that takes those insights and partitions customers into
actionable groups of similar customers. Profiling answers who the customers are and how they behave;
segmentation answers which customers belong together. In the analytical pipeline, profiling is the input that
makes segmentation and the later strategy possible. Profiling also drives automated action at scale. Platforms
such as the video's example, Amazon, keep collecting browsing history, basket contents and response data and
keep updating each customer's profile vector, and this live profile feeds recommendation algorithms, dynamic
price optimisation and tailored promotions. Moving from raw data through profiling and segmentation to targeted
strategy lets modern retailers replace gut feeling with automated, profitable customer experiences. Profiling is not
just static reporting: it is the core engine of customer-centred analytics.
◈ KEY IDEA
Treating all buyers identically wastes resources. Profiling organises raw data to reveal distinct customer habits,
combines demographic, preference and purchase records into one model and gives a vector of complete customer
activity; descriptive profiles then feed distinct segments, which drive automated personalised offers.
⚠ COMMON PITFALL
Mistaking profiling for segmentation, or collecting every data type without weighing its cost against the decision.

## Customer Profiling
◎ EXAM POINTER
List the five dimensions, collect the cheap ones first, arrange them in a profile matrix, look for patterns across
customers and hand the result to segmentation.
◍ IN PRACTICE
Four customers showed three patterns: frequent small spenders (A and C), a mid-spend regular (B) and a rare big
spender (D).
QUICK RECAP · TOPIC 1
Treating 10,000 customers alike gives poor conversion and misplaced stock; profiling reveals who they are.
Five dimensions: demographic, psychographic, purchase behaviour, preferences and response behaviour; profile = (d,
p, b, x, r).
Transactional and demographic data are cheap; psychographic and preference data need surveys: balance cost and
need.
Profile matrix patterns: A and C young and frequent, B mid-spend, D older with the highest income and spend.
Profiling describes; segmentation groups; live profiles feed recommendations, pricing and offers.

### 2       Segmenting Customers Using Conjoint Analysis
*Topic 2 of 6 · Serves Learning Objectives 1, 2*
IN ONE LINE
Conjoint analysis forces customers to rank complete product profiles, then a regression for each customer
turns the rankings into part-worth values that reveal what they really value and who shares those values.

### Why This Matters
The retailer is designing a new vehicle subscription package, but customers' preferences are sharply divided.
Some drivers want no upfront cost, while others put unlimited fast charging and extended warranties first. Simple
surveys fail to show what trade-offs drivers will really make. Three customers can look at the same product line-
up and rank it in completely different orders: one puts brand reputation above all, another wants the lowest price
and a third seeks a particular design. Because these priorities are hidden, overall sales figures do not show what
individual buyers care about. Why not simply ask? When asked directly, customers often say that every feature is
essential: maximum quality, instant delivery, extended warranties and minimal cost, all at once. Direct surveys
measure stated preferences, which collapse under real budget limits. Conjoint analysis measures revealed
preferences by making customers weigh up trade-offs between concrete product profiles, which exposes what
they actually value. A category manager launching a new bar of soap faces the same problem: ask whether
people want a low price, shea butter or a floral scent and everyone says yes to everything. By presenting complete
product bundles and forcing trade-offs, conjoint analysis lets us work backwards to how much value each feature
contributes.

## Conjoint Analysis
> *S TAT EDAGAINSTREVEALEDPREFERENCE , ANDTHEWORKF LO W*
Why ask for trade-offs                                                            The workflow, from rankings to segments
Direct survey                                              Conjoint analysis             1 define attributes and levels; design product profiles
every feature is "essential":                                 customers rank complete
stated preferences collapse                                 profiles: revealed preferences   2 collect each customer's rankings of the profiles
under real budgets                                           show true trade-offs
3 encode levels as dummy variables
Attribute                            Example levels
4 run a multiple regression for each customer
Brand                                Coke, Pepsi (dummy 1 or 0)
5 cluster the coefficient vectors
Type                                 regular 1, diet 0
Price                                $2 against $4 (numeric)                                             6 label the segments and derive strategy
the dependent variable is the preference score; the predictors are the
an attribute is a general feature; levels are its specific variants:
dummy-coded attributes; each beta shows the direction and size of a
clear, non-overlapping attributes are the prerequisite for valid scenarios
feature's effect on total preference
each row of the data matrix is one product profile; the column beside it
example: customer A has a price coefficient of −2.0 (very price
holds the customer's preference rank or score
sensitive); customer B has −0.5 and a brand coefficient of +2.4
changing one attribute level and watching the ranking move reveals the
the video says six steps but describes four or five (QA note)
value the customer places on that feature
*Figure 2.1 The attributes and levels, the dummy coding, the workflow and the coefficients of −2.0, −0.5 and +2.4 are the video's.*

### Attributes, Levels and Profiles
To analyse customer choices statistically, a product is first broken into its building blocks. An attribute is a
general product feature such as brand, price or type. Levels are the specific variants of each attribute, such as $2
against $4. Defining clear, actionable and non-overlapping attributes is the essential first step in building valid
conjoint scenarios. Attributes and levels are then combined into hypothetical product profiles. Instead of rating
single features, customers rank these complete profiles from most to least preferred, and by watching how a
customer's ranking changes when a single attribute level changes, we can infer the value they put on that feature.
This forms the basis of conjoint measurement. The four benefits for retail and brand managers, from the soap
demonstration, are that conjoint uncovers hidden feature values without asking customers directly, ranks which
attributes really drive choice, lets managers simulate new product concepts and price changes before spending
on manufacturing or shelf space and prevents over-engineering by stopping costly features that shoppers barely
reward.

### The Workflow: Dummy Variables, Regression and Clusters
Conjoint analysis follows a structured workflow that turns raw choices into market segments (the video calls it six
steps but describes four or five). We define the attributes and design the profiles, collect the customers' rankings,
apply multiple linear regression to turn the rankings into numerical preference coefficients and finally cluster these
coefficients to find distinct customer segments and the strategies that follow. Before the regression, the rankings
are placed in a structured matrix. Categorical attribute levels are encoded as binary dummy variables: for
instance, brand is coded 1 for Coke and 0 for Pepsi, and type is coded 1 for regular and 0 for diet, while price
levels are numeric. Each row of the matrix is one product profile and its column holds the customer's preference
rank. A multiple linear regression is then estimated for each customer. The dependent variable is the customer's
preference score for the profile, and the independent variables are the dummy-coded attributes. The estimated
beta coefficients show the direction and size of each feature level's effect on total preference: a large positive
beta means the level strongly raises the customer's satisfaction. Running the regression for each customer gives
separate preference vectors. For customer A the price coefficient β3 is −2.0, a high sensitivity to price rises; for
customer B the price coefficient is only −0.5 while the brand coefficient β1 is +2.4. These vectors show exactly
how preferences differ across the market.

## Conjoint Analysis

### From Coefficients to Segments
In the video's data set, three representative customers rank six soda configurations. Customer B ranks premium-
brand profiles highest and ignores moderate price rises; customer C favours regular over diet and shows balanced
sensitivity across all features. Estimating a regression for each customer gives a preference matrix in which each
row is a customer and each column is a beta coefficient for one attribute (the video reads customer A's price
coefficient as a high 2.0, dropping the minus sign). Cluster analysis then calculates the geometric distance
between preference vectors in coefficient space, using Euclidean distance: the distance between customers i and
j is the square root of the sum of the squared differences across all the betas. In the video, customers A and B
have the smallest distance and so are grouped in cluster one, the price-sensitive bargain hunters, while customer
C's distinct vector puts it in a separate cluster, the value-oriented pragmatists, with balanced feature weights. (The
stated coefficients, with B at −0.5 on price and a high brand weight, do not obviously fit that grouping; see the QA
note.) The clusters are labelled by interpreting the mean betas, and retailers use the segments to design offers
and prices for what each group values.

### Against Other Segmentation and Common Misconceptions
Demographic segmentation groups customers by who they are, such as age or income, but fails because two
consumers with the same demographic profile often have opposite preferences. Direct surveys ask what
customers say they value but fail because respondents rate every feature a high priority. Conjoint segmentation
groups customers by their preference weights, which predict real trade-off behaviour. Three misconceptions arise.
First, conjoint does not ask customers directly what they value: it infers preferences from shifts in rankings.
Second, it does not make rigid, non-overlapping boundaries: segments are fuzzy statistical clusters with natural
variation inside them. Third, rankings of hypothetical profiles are said to be highly predictive of real markets,
keeping a 70 to 85% correlation with actual purchase decisions (the video's figure). Conjoint analysis needs no
specialist black-box software: it can be run in Excel, Python or R. The profile rankings go in a spreadsheet matrix,
regression tools estimate the beta coefficients for each row and the coefficient matrix passes to a clustering step
such as K-means, which assigns the cluster labels. Because the workflow is transparent, business teams can
define segments interactively, decompose products into attribute levels, capture revealed trade-offs, estimate
individual preference vectors and cluster those vectors.

### Worked Example: the Soap Demonstration in Excel
The Excel demonstration uses four soap attributes, each with two levels: colour (pink or white), price (₹15 or ₹20),
fragrance (floral or citrus) and core ingredient (shea butter or cocoa butter). Two to the power four gives 16
possible combinations, and the data set holds 16 evaluated profiles rated on a 1 to 10 preference scale. Profile
P01, pink, ₹15, floral and shea butter, scores 8.8, while P16, white, ₹20, citrus and cocoa butter, scores 2.7. The
preference rating is the total score a customer gives a complete product, the raw whole-product reaction. The
regression engine does not understand words such as pink or shea butter, so each attribute is converted to binary
indicators: an attribute with L levels gets L − 1 dummy variables. In the dummy column for colour, the IF function
gives 1 where the cell says pink and 0 otherwise, and the formula is copied for all rows and columns. Three
assumptions are made. First, an additive utility model: overall utility is the sum of the main effects and interaction
effects are zero, so pink together with floral gives no extra synergy. Second, an orthogonal or balanced design: all
16 combinations are present equally, so the dummy predictors are uncorrelated and there is no multicollinearity.
Third, discrete level shapes: price is a categorical shift between ₹15 and ₹20 and not a continuous slope.

## Conjoint Analysis
> *THESOAPDEMONSTR AT ION : D ATA , DUMMIESANDREGRESSION*
The soap demonstration: data and set-up                                                                    Regression output and assumptions
Attribute                                     Level 1                            Level 2                  Result                                            Value
Colour                                        pink                               white                    R2                                                0.992 (p values below 0.05)
Price                                         ₹15                                ₹20                      Intercept (baseline soap)                         2.5938
Fragrance                                     floral                             citrus                   Pink against white                                +1.3125
Core ingredient                               shea butter                        cocoa butter             ₹15 against ₹20                                   +2.7625
4 attributes with 2 levels each give 24 = 16 profiles, each rated by                  Floral against citrus                             +0.6125
a customer on a 1 to 10 preference scale
Shea against cocoa butter                         +1.8375
Profile           Description                                                                    Rating                   each coefficient is a part-worth utility: the extra rating points gained
by switching from the baseline level to that feature
P01               pink, ₹15, floral, shea butter                                                 8.8

### Data Analysis, Regression: Input Y range = ratings (F1:F17); Input X
P16               white, ₹20, citrus, cocoa butter                                               2.7                        range = the four dummy columns (G1:J17); Labels ticked; new sheet
the rating is the customer's raw, whole-product reaction; the regression
Three assumptions
splits it into points for each feature, like a prism splitting white light
additive utility: no interaction effects

### L levels need L − 1 dummies: IF(B2 = "pink", 1, 0) gives 1 for pink and
0 otherwise; the baseline soap (white, ₹20, citrus, cocoa) scores 0 on all
balanced design: all 16 profiles present
price is a categorical shift, not a slope
*Figure 2.2 The four attributes, the 16 profiles, the ratings of 8.8 and 2.7, the R square of 0.992, the intercept of 2.5938 and the four part-worths*
are the video's; 2^4 = 16 recomputes.
In Excel, choose Data, Data Analysis, Regression (the transcript says Solver Pack; it is the Analysis ToolPak). The
Input Y range is the ratings column (F1 to F17) and the Input X range is the four dummy columns (G1 to J17); the
Labels box is ticked and the output goes to a new worksheet, regression_output. The R square is 0.992, so the
four main effects explain over 99% of the variation in ratings, and all the p values are well below 0.05. The
intercept is 2.5938, the expected score of the baseline soap: white, ₹20, citrus and cocoa butter.
Every other coefficient is a part-worth utility, the extra rating points gained by switching from the baseline to that
feature: pink adds 1.3125, ₹15 adds 2.7625, floral adds 0.6125 and shea butter adds 1.8375. The preference
rating was the input, what customers said about complete products; part-worth utility is the output, the hidden
scorecard that explains why one soap was rated above another. The coefficients are collected on a conjoint
summary sheet, with 0 for every baseline level.

## Conjoint Analysis
> *UTILITYSWING , REL AT IVEIMPOR TA NCEANDTHEPRICETRADE - OFF*
Utility swing and relative importance                                                             Checking the fit and the price trade-off
Attribute                                   Utility swing                           Importance            Soap                                                 Predicted                        Actual
> *Colour                                      1.3125                                  20.11%                Pink, ₹15, floral, shea                              9.12                             8.8*
> *Price                                       2.7625                                  42.34%                White, ₹20, citrus, cocoa                            2.5938                           2.7*
9.12 = 2.5938 + 1.3125 + 2.7625 + 0.6125 + 1.8375; small gaps arise because
> *Fragrance                                   0.6125                                  9.39%*
least squares fits one additive line to all 16 rows
> *Core ingredient                             1.8375                                  28.16%*
> *Total                                       6.525                                   100%*
Should we add shea butter and charge ₹20?
shea butter adds +1.8375; moving from ₹15 to ₹20 costs −2.7625:
Colour                                                       20.11%                                                                    net −0.925 utility points if the full rise is passed on
shoppers like shea butter but will not gladly pay ₹20 against ₹15
Price                                                                                             42.34%
Fragrance                              9.39%
look at cost efficiency, an intermediate price or targeted segments:
Ingredient                                                               28.16%
a premium ingredient does not give automatic price power
utility swing = highest part-worth minus lowest within an attribute: the
most an attribute can move preference; importance = swing ÷ total swing                               the model is compensatory (a big price cut can offset a weaker scent) and
importance depends on the levels tested: widen the price gap and price
only the colour share (20.11%) is spoken; the other shares are derived,                                                           takes a larger share
and the 6.525 total replaces a first calculation of "6.53"
*Figure 2.3 The part-worths, the total of 6.525, the 20.11%, the predicted 9.12 and the net of −0.93 are the video's; the other shares and the*
−0.925 recompute.

### Relative Importance and a Managerial Takeaway
Before turning part-worths into percentages we need the utility swing, the highest part-worth minus the lowest
within each attribute, the most that attribute can move preference when a customer goes from its weaker option
to its stronger one. For colour it is 1.3125, for price 2.7625, for fragrance 0.6125 and for core ingredient 1.8375,
each less the baseline of zero. The total utility swing is 6.525 (the video first says 6.53, and says 1.24 where it
means 1.84, then recalculates and deletes the first attempt). The relative importance of an attribute is its swing
divided by the total, expressed as a percentage: colour is 20.11%, and the others, worked out the same way, are
price 42.34%, fragrance 9.39% and core ingredient 28.16%, which add to 100%. Price is therefore the biggest driver
of preference, but the swing shows only how much room each attribute has to move preference within the options
tested. Two further assumptions apply here. Customers weigh pros and cons across attributes, so a strong price
cut can offset a less favoured fragrance or colour, and strict rules such as never buying a white soap at any price
are not modelled. And attribute importance depends on the levels tested: changing the price gap changes price's
share of importance.
As a check, a soap that is pink, ₹15, floral and shea butter has a predicted score of 2.5938 + 1.3125 + 2.7625 +
0.6125 + 1.8375 = 9.12 against an actual rating of 8.8, and the baseline soap is predicted at 2.5938 against an
actual 2.7. The small gaps arise because ordinary least squares fits one smooth additive line across all 16 rows
and does not force each prediction to hit its observed rating. A cost and price trade-off follows. Shea butter adds
1.8375 utility points, while raising the price from ₹15 to ₹20 costs 2.7625, a net fall of 0.925 (the video says 0.93)
if the whole rise is passed to shoppers.
So if a category manager asks whether to upgrade to shea butter at the cost of raising the price from ₹15 to ₹20,
the arithmetic says no: shoppers like shea butter but will not gladly pay ₹20 when ₹15 is the benchmark. The
manager should look at cost efficiency, an intermediate price or targeted segments, and should not assume that a
premium ingredient gives automatic price power.

## Conjoint Analysis
◈ KEY IDEA
Direct surveys often capture unrealistic demands. Evaluating concrete trade-offs shows what buyers truly value,
dummy variables represent distinct product features, regression gives a numerical weight for each attribute and
grouping similar customer vectors reveals natural market segments for tailored tiers and prices.
⚠ COMMON PITFALL
Believing conjoint asks customers what they want, or treating its segments as rigid boundaries; also reading
importance without remembering it depends on the levels tested.
◎ EXAM POINTER
Define attributes and levels, collect rankings, build the dummy matrix, regress for each customer, cluster the
coefficients, compute swings and relative importance and then test price against feature trade-offs.
◍ IN PRACTICE
In the soap data, shea butter (+1.8375) did not pay for a price rise from ₹15 to ₹20 (−2.7625): a net of −0.925.
QUICK RECAP · TOPIC 2
Surveys give stated preferences; conjoint ranks complete profiles to reveal real trade-offs.
Attributes and levels become dummy variables (L levels give L − 1 dummies); a regression for each customer gives
beta coefficients.
Cluster the coefficient vectors by Euclidean distance; label segments by their mean betas.
Soap demo: 16 profiles, R square 0.992, intercept 2.5938; part-worths 1.3125, 2.7625, 0.6125 and 1.8375.
Swing total 6.525: price 42.34%, ingredient 28.16%, colour 20.11%, fragrance 9.39%; shea butter does not justify ₹20.

### 3       Market Segmentation Using Cluster Analysis
*Topic 3 of 6 · Serves Learning Objectives 1, 2*
IN ONE LINE
Cluster analysis measures the distance between customers' preference vectors and groups the nearest ones
around centroids, giving segments built from preference patterns that are labelled by their average profile.

### Why This Matters
With thousands of driver preference records scored across price and brand prestige, the marketing team faces
data overload. The two staff cannot sort these many-sided preference patterns into clear customer targets by
hand. They need a data-driven method that groups similar preference profiles automatically and shows the hidden
structure. The platform calculates the pairwise distance between every customer's preference vector, and natural
groups appear: customers gather near common preference anchors and form distinct market segments.

## Cluster Analysis
A retailer with 10,000 customers faces a basic strategic challenge Every customer has different preferences on
price, brand reputation and product features Treating the whole population with a single pricing tier or one
marketing campaign wastes resources, confuses consumers and leaves value on the table To serve customers
well we must first analyse what drives their decisions: some react mainly to heavy discounts, others want luxury
brand prestige and a third group weighs technical specifications Intuition cannot group thousands of complicated
profiles accurately By modelling each customer's past choices, we turn subjective behaviour into a structured
preference vector, a multi-attribute array that measures how strongly the individual weights brand and feature
options Cluster analysis then works directly on the data and not on arbitrary demographic categories: it finds
natural groups from the preference patterns, and the resulting clusters form cohesive segments for targeted
pricing, tailored messages and product optimisation.
> *PREFERENCES PA CEANDEUCLIDEANDIS TA NCE*
Customers as points in preference space                                                          Euclidean distance between customers
dij = square root of the sum of (βik − βjk)2
premium seekers
Customer                    Price                   Brand                   Features
> *A                           −0.8                    0.2                     0.1*
brand                                                    balanced
> *loyalty                                                                                               B                           −0.7                    0.3                     0.2*
C                           weak                    high                    high
price focused              A to B: differences of 0.1 on each, so 0.01 + 0.01 + 0.01 = 0.03 and the
distance is the square root, 0.17; the video prints "approximately 0.7"
Pair                                Distance
price sensitivity
A to B                              0.17 (printed 0.7)
an illustrative picture: each customer is a coordinate; close points have
A to C                              0.9 (stated)
similar preferences; each ring is a cluster centroid, the cluster's mean profile
B to C                              0.67 (stated)
every point joins the nearest centroid, so the boundaries come from
distance rules, not from human bias                                              A and B are far closer to each other than to C, so they form cluster one
and C forms cluster two; at 0.7, A to B would not be the minimum
the video's two axes are price sensitivity and brand loyalty
*Figure 3.1 The two axes, the centroid idea, the three customers' coefficients and the stated distances of 0.9 and 0.67 are the video's; the dots*
are an illustration and the 0.17 is recomputed.

### Preference Space, Distance and Centroids
To see how clustering groups customers, picture a continuous preference space in which horizontal position
stands for price sensitivity and vertical position for brand loyalty. Every customer is a coordinate point in this
space, and the position mirrors what the customer values when buying. Distance in the space measures
similarity. Two customers close together have nearly identical coordinates and so nearly identical preferences,
and the straight-line distance between the points measures how different they are: a small distance means high
behavioural similarity. As the algorithm checks all the pairwise distances, it finds dense concentrations of points
and calculates their central location. This anchor point is the cluster centroid, the mean preference profile of all
customers in the group, which summarises their collective behaviour. With the centroids set, the space divides
naturally into segment territories: every customer point is assigned to the nearest centroid. These boundaries
come purely from distance rules and not from human bias, which gives an objective partition of the market.

## Cluster Analysis

### Worked Example: Three Customers
Take three customers with regression coefficients for price, brand and features. Customer A has −0.8, 0.2 and 0.1;
customer B has −0.7, 0.3 and 0.2; customer C shows weak price sensitivity but high brand and feature interest
(the values are not given). To decide whether A and B belong in the same segment, we find their Euclidean
distance: subtract the matching coefficients, square the differences, add them and take the square root. The
differences are 0.1, 0.1 and 0.1, whose squares give 0.01 + 0.01 + 0.01 = 0.03, so the distance is √0.03, about 0.17
(the video says "approximately 0.7"). The distance from A to C is 0.9 and from B to C is 0.67, as stated (these
cannot be rebuilt without C's values). Comparing the three distances shows that A and B are much closer to each
other than either is to C, so the algorithm joins them in cluster one, labelled price-focused, and C, separated by
large distances, forms cluster two, labelled brand-and-feature-focused. With a distance of 0.7 between A and B, B
would be closer to C (0.67) and the grouping would not hold, so 0.17 is the figure that fits the conclusion.
FROM LO GSTOLABELLEDSEGMENTS
From logs to labelled segments                                                 Three segments and their actions
1 ingest transaction logs                                                             Price focused
purchase history, frequency, cart contents                                            dominated by price sensitivity
action: discount promotions and value messaging
2 fit a regression for each customer
gives a preference coefficient matrix                                                 Premium seekers
high brand and feature weights, low price sensitivity
action: prestige branding, exclusive features, premium prices
3 build a pairwise distance matrix
separation of every customer pair
Balanced buyers
equal weight on every attribute
4 run K-means
action: mid-tier pricing; quality and overall value
nearest neighbours around moving centroids
5 read the centroid profiles                                                                                     Why preference beats demographics
mean coefficients; bar charts per cluster                                                                an age band of 25 to 35 mixes every taste; a budget-conscious
student and a retired bargain hunter share high price sensitivity,
so one preference cluster can span very different demographics
6 label and deploy
descriptive names and targeted actions
preference segments match the real decision drivers: higher response and
better campaign efficiency than conflicting demographic groups
*Figure 3.2 The stages of the pipeline, the three labels, their actions and the demographic comparison are the video's.*

### The Pipeline and the Labels
Turning raw customer data into strategy follows a pipeline. First, raw transaction logs are ingested, showing
purchase history, frequency and cart contents. Second, a regression model is fitted for each customer to isolate
their own attribute weights and output a structured matrix of preference coefficients. Third, the pipeline builds a
pairwise distance matrix of the separation between every pair of customers. Fourth, the distances feed a
clustering algorithm such as K-means, which repeatedly groups the nearest neighbours around moving centroid
points. Fifth, once the algorithm converges, the centroid profile of each cluster is found by averaging the
coefficients of all its members, and bar charts show what each segment values, such as strong price sensitivity or
a strong brand focus. Sixth, the analytical profiles become operational segments: teams give descriptive labels
from the centroid traits and deploy targeted strategies. In the three-cluster case in the video, cluster one,
dominated by price sensitivity, is named price-focused; cluster two, with high brand and feature weights and low
price sensitivity, is named premium seekers; and cluster three, with equal weight on every attribute, is named
balanced. Price-focused buyers receive aggressive discount promotions and value messaging; premium seekers
receive prestige branding, exclusive feature launches and premium pricing; balanced buyers receive mid-tier
pricing with messages about balanced quality and overall value.

## Cluster Analysis

### Why Preference Beats Demographics
Traditional marketing relies on demographic segmentation, grouping customers by age, income or region. But
within a single band, such as ages 25 to 35, preferences vary widely: price sensitivity, brand loyalty and feature
interest are all mixed, which makes noisy, inefficient segments. Preference-based clustering groups customers
directly by their quantified attribute weights, so every segment holds customers with similar preferences whatever
their demographics, and customers inside a cluster react alike to market offers. It often shows that the same
buying preferences cut across very different demographics: a budget-conscious college student and a retired
bargain hunter share high price sensitivity, and clustering joins them in one segment, which allows one effective
campaign across demographic boundaries. The strategic effect is large. Demographic segments hold conflicting
preferences, so targeted offers have low predictive accuracy and response rates, while preference-based
segments, matched to the real drivers of decisions, give much higher response rates, better campaign efficiency
and better execution of pricing strategy. Cluster analysis bridges raw customer data and action: it turns individual
preference vectors into a distance space, finds natural clusters and interprets the centroid profiles, so that leaders
can cut guesswork and allocate resources better.

### Worked Example: the K-means Demonstration in Excel
The Excel demonstration takes an Indian grocery retailer (the video calls it Kirana Cart) that wants to group
customers by how much they spend and how often they visit, using a compact sample of 12 customers, C01 to
C12, so that every formula and step is visible. First, the minimum, maximum and range are found for monthly
spend in rupees and monthly visits: spend runs from ₹1,200 to ₹9,200 and visits from 2 to 6. Distances computed
on raw numbers would let rupees swamp visits, so both variables are rescaled to a common 0 to 1 scale by min-
max normalisation, (x − min) ÷ range, copied down the 12 rows. Next, starting centroids are set for k = 3 clusters:
(0.15, 0.15) for the first, (0.45, 0.85) for the second and (0.85, 0.20) for the third. These are only initial guesses
that Solver will refine. Three clusters are chosen because the data show, at a glance, a group with low normalised
spend and visits, a group with more spend and more visits and a group with high spend but few visits. For each
customer the distance to each of the three centroids is the square root of the sum of squared differences,
calculated with SQRT(SUMXMY2(point, centroid)).
> *K - MEANSINEXCEL : SET - UP , SO LV ERANDSEGMENTS*
K-means in Excel: a grocery example                                                                   Solver and the three segments
Step                    What it does                                                                 Solver set-up                   Choice
Data                    12 customers; spend ₹1,200 to ₹9,200; visits 2 to 6                          Objective                       minimise J25 (total minimum distance)
Normalise               (x − min) ÷ range puts both on a 0 to 1 scale                                Variable cells                  the centroid coordinates
Distance                SQRT(SUMXMY2(point, centroid))                                               Constraints                     each between 0 and 1
Assign                  MATCH(MIN(distances), distances, 0)                                          Method                          Evolutionary (MIN and MATCH are non-smooth)
Fit measure             J = minimum distance; K = J squared
without normalising, rupees would swamp visits in the distances                            J25 falls from about 1.477 to 0.783 and the sum of squared distances to 0.80;
"cannot improve the current solution" is a normal stopping message, not an error
Starting centroid                                  Spend                              Visits
> *Cluster 1                                          0.15                               0.15           Segment (profile with COUNTIF, AVERAGEIF, SUMIF)              Action*
> *Cluster 2                                          0.45                               0.85*
Light or occasional buyers                                    reward on the fourth monthly visit
> *Cluster 3                                          0.85                               0.20*
Frequent top-up buyers                                        fresh dairy and daily essentials; basket add-ons
three clusters were chosen by eye: low spend and visits; moderate spend
with frequent visits; high spend with few visits
Bulk or stock-up shoppers (C09 to C12)                        larger packs, staple combos, value bundles
the transcript's centroid values are read in pairs as above; the 12-row data
table itself is not spoken
the assignments did not change after optimising: three clusters fit the data
(the spoken "0.783" and "0.80" are the two totals)
*Figure 3.3 The spend and visit ranges, the starting centroids, the formulas, the Solver settings, the 0.783 and the three segments with their*
actions are the video's; the 1.477 is read from "1.4 double seven".

## Cluster Analysis
A MATCH and MIN formula finds the nearest centroid and assigns cluster 1, 2 or 3; a further column holds the
shortest distance (J) and another its square (K), which tracks the within-cluster sum of squares. The formulas are
copied down to row 23, and the total of the minimum distances in J25 starts at about 1.477. Solver then refines
the centroids: the objective is to minimise J25, the total minimum Euclidean distance, by changing the centroid
cells, subject to each being between 0 and 1, using the Evolutionary method because the MIN and MATCH
functions make non-smooth, step-like changes. If Solver says it cannot improve the current solution, that is a
normal stopping message and not an error.
The total distance falls to 0.783 and the sum of squared distances to 0.80, and the assignments stay the same,
which confirms that three clusters fit the data. Finally, COUNTIF, AVERAGEIF and SUMIF on the raw spend and
visits profile the segments. They are named light or occasional buyers (the first cluster), frequent top-up buyers
(the second) and bulk or stock-up shoppers (the third, customers C09 to C12). A scatter chart of the two columns
shows the three groups. The business use follows: bulk shoppers benefit from larger pack sizes, monthly staple
combinations and value bundles; frequent top-up buyers, with moderate spend and high visit frequency, rely on
fresh dairy, produce and fast daily essentials; light or occasional buyers can be targeted with incentives to visit
more often, such as a reward on the fourth monthly visit; and high-frequency shoppers can be nudged with cross-
category basket add-ons instead of margin-eroding broad discounts. Knowing whether revenue comes from
frequent small baskets or fewer large trips helps managers plan replenishment, timing, checkout flow and home
delivery slots.
◈ KEY IDEA
Uniform marketing overlooks customer differences. Preference vectors quantify individual choices to capture real
market diversity, short geometric distances show similar preferences, clustering groups the nearest neighbours
around central anchor points and the average cluster profiles reveal distinct buyer types for tailored pricing and
promotions.
⚠ COMMON PITFALL
Normalising nothing (so one variable swamps the other), or choosing the number of clusters without looking at the
data; also reading a Solver stopping message as an error.
◎ EXAM POINTER
Normalise the variables, set starting centroids, compute distances, assign the nearest centroid, minimise the total
distance with Solver, profile the segments and act.
◍ IN PRACTICE
The 12-customer example settled on three segments with a total distance of 0.783, matching the starting guess of
three clusters.

## Cluster Analysis
QUICK RECAP · TOPIC 3
Customers are points in preference space; small distance means similar preferences; a centroid is a cluster's mean
profile.
Distance between A (−0.8, 0.2, 0.1) and B (−0.7, 0.3, 0.2) is √0.03 = 0.17 (the video prints 0.7): A and B cluster; C
stands apart.
Pipeline: logs, regression for each customer, distance matrix, K-means, centroid profiles, labels and actions.
Preference clusters beat demographic bands: one cluster can hold a student and a retired bargain hunter.
Excel K-means: normalise, three starting centroids, SUMXMY2 distances, Solver (Evolutionary) minimises the total
distance to 0.783.

### Part B: Lesson 2 · Customer Value
Customer Lifetime Value
*Topic 4 of 6 · Serves learning objectives 1, 2*
IN ONE LINE
Customer lifetime value adds up a customer's expected future profit, reduced for customers who leave and for
the time value of money, and the multiplier (1 + d) ÷ (1 + d − r) does the sum in one step.

### Why This Matters
Marketing plans to cut budgets for entry-level scooter riders because their first purchase margin looks slim. The
staff see that judging a customer by the first transaction alone badly underestimates long-term financial worth,
and that recurring subscription revenue needs a multi-year view. Three years of recurring subscription revenue
from these riders earns far more than the first sale, and multiplying a stable monthly margin by a loyalty-adjusted
lifetime multiplier shows the true value of winning and keeping them. When a retailer looks at a customer's first
visit, the ledger shows a single transaction. Suppose a new buyer places an order that earns ₹500 of net profit.
Most accounting systems record this isolated event and close the entry. But judging acquisition on the first
transaction alone creates a large blind spot, by treating an ongoing relationship as a static one-off. Now suppose
the same customer returns month after month. The single transaction becomes a continuous cash flow over eight
months, each visit giving the same ₹500. What began as an isolated ₹500 is now a sequence of recurring
earnings: the first visit alone shows ₹500, but eight periods add up to ₹4,000 of profit. Focusing on first-purchase
figures leads businesses to undervalue repeat relationships and risks poor choices on acquisition and growth.

## Customer Lifetime Value
> *ONEPURCHASEAGAINSTAREL AT IONSHIP , ANDTHEMODEL*
One purchase against a relationship                                                                          The loyalty-adjusted model
Variable                                    Meaning
₹500               first visit only: ₹500
Profit per period (m)                       net contribution
Loyalty rate (r)                            share of customers returning
₹500        ₹500          ₹500              ₹500      ₹500         ₹500          ₹500         ₹500   Discount rate (d)                           future money in today's terms
Expected lifetime                           follows from the loyalty rate
eight periods of ₹500: ₹4,000 of profit
judging acquisition on the first transaction treats a relationship as a one-off
loyalty gate                        discount filter                    present value
event and risks poor choices on acquisition and growth
some customers leave                     future profit shrinks              what is left adds up
Three questions CLV answers
1 how much to spend to acquire a customer                                                                                       multiplier = (1 + d) ÷ (1 + d − r); CLV = m × multiplier
2 which segments deserve premium resources
simple CLV, profit times expected periods, assumes customers never leave
and ignores the time value of money: both are unrealistic
3 how much to spend on loyalty programmes
the multiplier compresses the whole infinite series of discounted,
loyalty-weighted profits into one ratio
*Figure 4.1 The ₹500 and ₹4,000, the three questions, the four variables, the two filters and the multiplier formula are the video's.*

### Three Questions and the Model
Commercial leaders must answer three questions. First, how much capital can reasonably be spent to acquire a
customer? Second, which customer segments deserve premium resources? Third, how much of the budget
should go to loyalty programmes? Customer lifetime value (CLV) is the quantitative framework that answers all
three. In its simplest form it multiplies the profit per period by the total number of expected active periods. But
assuming customers stay for ever with no churn is unrealistic: in real commercial relationships customers are lost
over time. Future earnings also carry less weight today than immediate cash. A complete model must therefore
include both loyalty probabilities and a discount rate. Four variables are tracked. First is the profit per period, the
net contribution. Second is the loyalty rate, the share of customers who come back each period. Third is the
discount rate, which turns future income into present value. Fourth is the expected lifetime, which follows from
the loyalty rate. Together they form the engine of lifetime value. The dynamic can be pictured as a two-stage filter
operating in every period. First, cash flows pass through a loyalty gate where a share of customers leave. Second,
the surviving profits pass through a discount filter that shrinks future value because of the opportunity cost of
money. Only the net present value that is left adds up to total lifetime value.

### The Value Multiplier
Calculating every future period separately takes time, but the infinite series can be compressed into one ratio, the
customer value multiplier. Written out, the multiplier equals one plus the discount rate, divided by one plus the
discount rate minus the loyalty rate: (1 + d) ÷ (1 + d − r), where d is the discount rate and r the loyalty rate.
Multiplying the profit per period by this ratio gives the present value of the whole lifetime at once: CLV = m × (1 +
d) ÷ (1 + d − r), where m is the profit per period.

## Customer Lifetime Value
> *THE WORKED EXAMPLE, SENSITIVITY AND SPENDING DECISIONS*
A subscription software customer ($)                                                                  How sensitive is CLV?
Input                                                    Value                                 Loyalty rate                                       Multiplier
Annual profit per customer                               $300                                  70%                                                2.75
Annual loyalty rate                                      80%                                   80%                                                3.67
Annual discount rate                                     10%                                   90%                                                5.50
Multiplier                                               1.10 ÷ (1.10 − 0.80) = 3.67                                 small gains in loyalty give large, non-linear gains in value
(1.10 ÷ 0.40, 1.10 ÷ 0.30 and 1.10 ÷ 0.20 recompute)
> *CLV                                                      300 × 3.67 = $1,100*

### Acquisition channel                                CLV
Year                                Profit                                     Present value

### Search (higher loyalty)                            $800
1                                   $300                                       $300

### Social (churns faster)                             $500
2                                   $240                                       $218

### moving budget towards the higher-CLV channel raises efficiency
3                                   about $192                                 $157 stated
without raising total marketing spend
year 2: 300 × 0.8 = 240, discounted at 10%: 218; year 3: 300 × 0.82 = 192,
discounted twice: 158.7 (the video says 157); the whole series sums to 1,100

### A telecom loyalty programme
$50 a user a year lifts annual loyalty from 95% to 97%:
so $1,100 is the most the firm can spend on acquisition and still
CLV rises by over $200, a return of 4 to 1 on the spend
break even over the relationship
*Figure 4.2 The $300, 80%, 10%, 3.67 and $1,100, the years one to three, the 2.75, 3.67 and 5.50 multipliers, the $800 and $500 channels and the*
95% to 97% programme are the video's; the multipliers recompute.

### Worked Example: a Subscription Software Customer
A subscription software company's records show an annual profit of $300 per customer and an annual loyalty rate
of 80%, and the firm uses a 10% annual discount rate for its cost of capital. Step one finds the customer value
multiplier. The numerator is 1.10 and the denominator is 1.10 − 0.80 = 0.30, so the multiplier is 1.10 ÷ 0.30 = 3.67.
To see where 3.67 comes from, look at the periods. In year one the profit is $300. In year two, loyalty cuts the
expected profit to $240, which discounts to a present value of $218 (240 ÷ 1.10). In year three the profit falls
further, to $192 before discounting, which the video gives as $157 (discounting twice gives 158.7). Summing all
the discounted future periods gives the total. Step two finds the total lifetime value: $300 × 3.67 = $1,100. This is
the total net present value expected from a new customer, so the business can justify spending up to $1,100 on
acquisition and still break even over the relationship.

### Sensitivity and Decisions
Lifetime value is extremely sensitive to the loyalty rate. At a baseline loyalty rate of 70% the multiplier is 2.75;
raising it to 80% lifts the multiplier to 3.67; and pushing it to 90% lifts it to 5.50. Small gains in loyalty give large,
non-linear increases in lifetime value. This sensitivity changes how acquisition channels should be chosen.
Suppose an e-commerce retailer wins customers through search and social channels. Search customers are
more loyal and give a CLV of $800, while social customers leave faster and give $500. By moving marketing
budget towards the higher-CLV channel the retailer improves acquisition efficiency without raising total marketing
spend. CLV also judges loyalty investments. Imagine a telecom company that spends $50 a year per user on a
loyalty programme which raises annual loyalty from 95% to 97%. The multiplier formula shows that this 2-point
gain lifts customer lifetime value by over $200, a return of 4 to 1 on the loyalty spend (the profit per period and the
discount rate are not given, so this cannot be rebuilt). In summary, CLV is a rigorous framework for judging long-
term customer relationships: it guides acquisition spending, improves segmentation and justifies loyalty
programmes. But business conditions change all the time, so organisations must recalculate loyalty rates, profit
margins and discount parameters regularly to keep the lifetime estimates accurate and in line with the market.

## Customer Lifetime Value
◈ KEY IDEA
Single purchases show only a fraction of buyer value. Customer lifetime value measures cumulative earnings over
time, future cash flows decay through churn and discounting, a scalar multiplier compresses the periods into one
figure and the result sets the highest viable acquisition spend and justifies loyalty programmes.
⚠ COMMON PITFALL
Judging a customer by the first sale, or assuming customers never leave and ignoring the time value of money.
◎ EXAM POINTER
Find the profit per period, the loyalty rate and the discount rate, compute (1 + d) ÷ (1 + d − r), multiply by the profit
and compare the result with acquisition cost.
◍ IN PRACTICE
A $300-a-year customer with an 80% loyalty rate and a 10% discount rate is worth $1,100, so acquisition up to
$1,100 breaks even.
QUICK RECAP · TOPIC 4
A ₹500 first visit hides ₹4,000 over eight periods: value the relationship, not the first sale.
CLV needs profit per period, loyalty rate, discount rate and lifetime; churn and discounting both shrink future profit.
Multiplier = (1 + d) ÷ (1 + d − r); CLV = profit × multiplier: 300 × 1.10 ÷ 0.30 = $1,100.
Loyalty 70%, 80% and 90% give multipliers 2.75, 3.67 and 5.50: small loyalty gains, large value gains.
Use CLV to cap acquisition spend, move budget to better channels ($800 against $500) and test loyalty programmes.

### 5       Assessing Customer Value Using Monte Carlo Simulation
*Topic 5 of 6 · Serves Learning Objective 2*
IN ONE LINE
Simulating thousands of random customer journeys, with Markov states for the customer's stage, replaces a
single value estimate with a distribution, so risk, percentiles and the chance of a loss can be read off and
compared across strategies.

### Why This Matters
The retailer's board wants precise forecasts of customer value, but weather changes, shifts in ride frequency and
sudden cancellations make a single lifetime value estimate risky for financial planning. The two staff must weigh
thousands of possible future customer journeys to measure the financial risk. A simulation on a workstation fills
the screen with thousands of probabilistic customer paths and shows a distribution curve of expected earnings
and not one static forecast.

## Monte Carlo Simulation
Traditional models often collapse future behaviour into one point estimate A retailer might predict that a newly
acquired customer will generate exactly $500 of lifetime value, but this single number implies a certainty that
does not exist Real customers do not follow set paths: they vary widely in purchase frequency, loyalty and total
spend over time Customer behaviour is so variable because lifetime value is made of several uncertain drivers
Purchase frequency changes from month to month; loyalty is probabilistic, not guaranteed; and the profit on each
purchase moves with the product mix Multiplying fixed averages compounds the error and hides the true
operating and financial risk of an acquisition strategy When these drivers are projected over time, customer
journeys split into very different paths.
Over a three-month horizon, some customers buy in month one and others do not, and by month three the paths
have branched into a complex tree: one customer reaches $800 of cumulative value while another leaves at once,
leaving a net loss after the cost of acquisition. Instead of asking for one prediction that will almost certainly be
wrong, we should ask what the whole distribution of possible customer values is and how likely each outcome is.
Moving from point predictions to probability distributions lets a business quantify risk, prepare for downside
scenarios and allocate marketing capital with statistical rigour.
FROMAPOINTESTIM AT ETOADISTRIBUTION
A single number hides the risk                                                               The four-step simulation loop
A point estimate                                       1 define the business problem and the uncertain inputs
"this customer is worth exactly $500" implies certainty:
real customers do not follow deterministic paths                     2 give each input a probability distribution
3 run thousands of trials, sampling random values
purchase frequency changes month to month
4 analyse the output: percentiles, expected value
loyalty is probabilistic, not guaranteed
profit per purchase moves with the product mix
Distribution                   Use for
multiplying fixed averages compounds error and masks the true risk of
Bernoulli                      yes or no events: buy or churn
an acquisition strategy; over three months paths branch widely:
one customer reaches $800, another leaves at once with a net loss
Uniform                        equal likelihood across a range, e.g. discount rate
ask for the full distribution of customer values and how likely each
Normal                         values around an average, e.g. profit per order
outcome is, so the downside can be quantified and prepared for
the histogram of simulated results is built from simulated
experience, not theory: it shows the centre, spread and bounds of
one roll of the die gives one path; repeating it 1,000 times maps the                                                customer lifetime value
whole range of behaviour
*Figure 5.1 The $500 estimate, the three uncertain drivers, the four-step loop and the three distributions are the video's.*

## Monte Carlo Simulation

### The Four-Step Framework and the Distributions
To build a probabilistic model we use Monte Carlo simulation, a thought experiment repeated thousands of times.
Imagine simulating one customer's journey by drawing random variations for each uncertain event: one roll of the
die gives one path, but repeating the process 1,000 times shows the whole distribution of behaviour and turns raw
uncertainty into usable insight. The framework is a strict four-step loop. First, define the business problem and
identify all the uncertain inputs. Second, model those inputs by giving each a suitable probability distribution.
Third, run the simulation loop thousands of times, sampling random values to compute outcome scenarios.
Fourth, analyse the combined output distribution to extract decision metrics such as percentiles and the expected
value. Step two means choosing the right distribution for each uncertain variable. For binary events, such as
whether a customer buys or leaves, a Bernoulli distribution is used. For parameters with equal likelihood across a
range, such as discount rates, a uniform distribution is used. For parameters that cluster around an average, such
as profit per order, a normal distribution captures the symmetric spread. Once the inputs are specified, the
simulation engine generates random draws and calculates outcome values over thousands of runs. As the runs
add up they form an empirical histogram of outcomes. The distribution is built from simulated experience and not
from theoretical assumptions, and it shows the central tendency, spread and extreme bounds of customer
lifetime value.

### Markov Chains and Convergence
Customers move through distinct stages in their relationship with a brand, and this lifecycle can be modelled as a
Markov chain over a set of states. Take three states: recent purchaser, less recent purchaser and inactive. A
customer's future behaviour is strongly linked to the current classification, so tracking the state is essential for
accurate lifetime value forecasts. Moves between states are governed by a state transition matrix. A key principle
of a Markov chain is the memoryless property: the chance of moving to a future state depends only on the current
state, not on past history. For example, a recent purchaser may have a 60% chance of staying recent, a 30%
chance of becoming less recent and a 10% chance of becoming inactive. Now open up a single simulation run for
one period. The system generates a uniform random number between 0 and 1 and compares it with the
cumulative transition probability for the customer's current state. If the draw falls inside the purchase threshold, a
purchase happens, profit is earned and the customer's state is updated; otherwise the customer moves towards
inactivity, and cumulative value is updated. One simulation run is only one plausible reality, so for statistical
stability the loop is repeated at scale.
At 10 runs the outcome distribution is erratic and unreliable; at 1,000 runs the main patterns begin to appear; and
at 10,000 runs the distribution converges fully, which stabilises the estimated mean, median and tail risks so that
management can decide with confidence.

## Monte Carlo Simulation
> *MARKOVS TAT ESANDTHEEFFECTOFMORERUNS*
A Markov chain of customer states                                                                  More runs, more stability

### Number of runs                 What the distribution looks like
Recent purchaser                    Less recent purchaser                        Inactive
10                             erratic and unreliable
From recent purchaser                                                       Chance                1,000                          main patterns begin to appear
stays recent                                                                60%
10,000                         converges: mean, median and tail risk stable
becomes less recent                                                         30%
a single run is one plausible reality: repeat the loop at scale so
becomes inactive                                                            10%
management can decide with confidence
a state transition matrix holds these chances; the memoryless property
means the next state depends only on the current state, not on history
Why a state model
One simulated period
a customer's future behaviour is strongly tied to the current
state, so tracking the state is essential for lifetime value
1 draw a uniform random number between 0 and 1
forecasts
2 compare it with the cumulative transition chances
only the recent-purchaser row is given in the video; the other rows are not
3 update the state; add profit if a purchase occurs
*Figure 5.2 The three states, the 60%, 30% and 10% row, the one-period steps and the 10, 1,000 and 10,000 runs are the video's.*
Worked Example: Is an Acquisition Worth It?
An e-commerce retailer spends $50 to acquire a new customer. Historical data show a 75% chance that the
customer buys in period one, which earns $40 of profit. If the customer buys in period one, there is a 65% chance
of buying again in period two, which earns $35. Customers who do not buy in period one bring no further revenue.
Trace two simulation runs. In run one the random draw for period one is 0.85, above the 75% threshold, so the
customer does not buy and the net lifetime value is −$50. In run two the draw for period one is 0.45, which
triggers a purchase, and the draw for period two is 0.60, which triggers a second purchase, so the total net value
is −50 + 40 + 35 = +$25. Running the model 10,000 times gives a full outcome distribution. The video reports an
average lifetime value of $18.50 per customer, a median of $25, a 25th percentile of −$50 (so 25% of acquired
customers give a total loss on acquisition) and a 75% overall chance of a positive customer lifetime value.
These figures cannot be produced by the model as described, whose three outcomes are −$50 with probability
25%, −$10 with probability 26.25% (a single purchase) and +$25 with probability 48.75%: they give an exact
average of −$2.94, a median of −$10 and a 48.75% chance of a positive value, and over half of acquired
customers would lose money (see the QA note). The method is what matters. Finally, strategic decisions can be
judged under uncertainty. Suppose marketing proposes a $2 promotional follow-up in period two that lifts the
repurchase probability from 65% to 80%. Simulating this strategy gives an expected lifetime value of $19.60 in the
video, a net gain despite the added cost (with the model as described the expected value moves from −$2.94 to −
$0.50). Because the simulation shows both the upside and the downside risk, leaders can fund initiatives with
statistical confidence.

## Monte Carlo Simulation
> *THEWORKEDDECISION : S TAT EDRESU LT SAGAINSTTHEMODEL*
An e-commerce acquisition, two simulated runs                                              Stated results against the model as described
Assumption                                                                Value                Measure                                                Video                        Exact
Cost to acquire a customer                                                $50                  Average value                                          $18.50                       −$2.94
Chance of a period-one purchase; profit                                   75%; $40             Median                                                 $25                          −$10
Chance of a period-two purchase after buying; profit                      65%; $35             Chance of a positive value                             75%                          48.75%
No period-one purchase                                                    no further revenue   Chance of a total loss of $50                          25%                          25%
With the $2 follow-up                                  $19.60                       −$0.50
Run        Draws                                                  Net value
exact: −$50 with 25%, −$10 with 26.25% (buys once only) and +$25 with
> *1          0.85 > 0.75: no purchase                               −$50                                         48.75% (buys twice): 0.25 × (−50) + 0.2625 × (−10) + 0.4875 × 25 = −2.94*
> *2          0.45 then 0.60: two purchases                          +$25 (−50 + 40 + 35)*
the video's average, median, 75% and $19.60 cannot be produced by the
a draw below the threshold means a purchase: 0.45 is under 0.75 and                           model as described (see the QA note); the method is what to learn
0.60 is under 0.65, so run two buys twice
with the follow-up, 0.75 × (40 − 2 + 0.80 × 35) − 50 = −0.50, a gain
strategy test: a $2 follow-up in period two lifts repurchase from 65% to
of $2.44 over −2.94
80%; the video says expected value rises to $19.60 despite the cost
run thousands of times, the empirical average, percentiles and loss
the simulation puts both the upside and the downside risk on the table
probability would converge to the exact values
before capital is committed
*Figure 5.3 The $50, 75%, $40, 65% and $35, the two runs, the draws and the stated results are the video's; the exact outcomes and the −$2.94*
and −$0.50 are derived.
◈ KEY IDEA
Single values hide the natural variation in customer behaviour. Probability distributions reveal the true operating risk,
Markov state transitions model evolving purchase journeys, repeated computational runs create stable empirical
histograms and comparing outcome distributions quantifies the downside loss and the upside gain.
⚠ COMMON PITFALL
Quoting one lifetime value as if it were certain, or trusting simulation statistics without checking them against the
model that produced them.
◎ EXAM POINTER
Define the problem and uncertain inputs, assign distributions, run thousands of trials with random draws and read
the mean, percentiles and chance of loss; compare strategies on the same inputs.
◍ IN PRACTICE
Two runs of the $50 acquisition gave −$50 (no purchase) and +$25 (two purchases): one path is only one plausible
reality.

## Monte Carlo Simulation
QUICK RECAP · TOPIC 5
A point estimate such as $500 implies certainty; frequency, loyalty and margin are all uncertain.
Four steps: define the problem, assign distributions (Bernoulli, uniform, normal), run thousands of trials, analyse
percentiles and expected value.
Markov chain: states recent, less recent and inactive; the next state depends only on the current one (60%, 30% and
10% from recent).
10 runs are erratic, 1,000 show patterns and 10,000 converge.
Worked case: −$50 or +$25 in two runs; the exact model gives −$2.94 on average, against the video's $18.50.

### 6       Customer Churn Analysis
*Topic 6 of 6 · Serves Learning Objectives 1, 2*
IN ONE LINE
Instead of labelling customers active or churned by a cut-off, churn analysis scores each one with a
continuous activity probability from recency and frequency, and multiplies it by potential value to direct loyalty
spending.

### Why This Matters
Dashboards show hundreds of registered subscription riders with no activity traces over 90-day windows and no
explicit cancellation notice. Telling a temporary break from a permanent departure is impossible at first glance.
The staff must study recency and frequency patterns to isolate high-risk accounts before permanent loss
becomes inevitable. One of them pulls out the dormant profiles by taking recency (weeks without a transaction)
and frequency (depth of history) from the purchase logs, and probability-weighted activity likelihoods show how
the decay in recency predicts a customer's chance of returning across the whole base.
Imagine a retail business with 1,000 active buyers last year Today, 400 have made no repeat purchase Standard
reporting counts this as customer loss, but have all 400 really gone? Some have left for good, while others are
simply between normal buying cycles Treating them alike wastes marketing capital and distorts revenue
projections.

## Churn Analysis
> *WHOHASREAL LY GONE , ANDTHERECENCYANDFREQUENCYM AT RIX*
Who has really gone?                                                           Recency and frequency
recency = time since the last purchase; frequency = purchases to date
600 repeat buyers                                                400 silent
Short gap, high frequency                              Long gap, low frequency
of 1,000 active buyers last year, 400 made no repeat purchase: some have               engaged, loyal                                         likely churners
left for good, others are between normal buying cycles
loyalty rate: share still active; churn rate: share lost; churn = 1 − loyalty
rate, so a 60% loyalty rate means a 40% churn rate                    Long gap, high frequency                               Short gap, low frequency
at risk, in decline                                     new, untested
The binary cliff
silent for 12 weeks means churned: a customer at 11 weeks is active                 the recency counter rises with every silent day and resets to zero at
and one at 12 weeks is abandoned: an arbitrary cut-off creates                 each purchase, like a dimming light that a purchase switches back on
sudden drops that do not reflect real behaviour
example: a customer who bought twice a month for a year and has been
silent for 15 weeks: a naive rule says churned, but the history
offsets the silence, giving a 65% activity probability
instead give each customer a continuous activity probability from 0 to
100%: a risk-ranked engine for loyalty decisions                         good churn models balance recency against frequency: loyal buyers
often pause without leaving
*Figure 6.1 The 1,000 buyers, the 400 silent, the 60% and 40%, the 12-week cut-off, the four cells of the matrix and the 15-week example with*
65% are the video's.

### Loyalty, Churn and the Problem with Cut-offs
At the level of the whole base, customer health is measured by the loyalty rate and the churn rate. The loyalty rate
is the share of customers who remain active, and the churn rate is the share lost. Because the two states split the
base completely, the churn rate equals one minus the loyalty rate: a 60% loyalty rate means a 40% churn rate.
Traditional models force customers into a rigid yes-or-no category, active or churned. If a cut-off rule marks
anyone silent for 12 weeks as churned, a customer at 11 weeks counts as active while one at 12 weeks is written
off. This artificial barrier hides real behaviour and makes sudden, arbitrary drops in the metrics, instead of
showing realistic trends. Predictive churn analysis removes binary cut-offs by placing customers on a continuous
activity probability scale: each customer is given a calculated likelihood, from 0 to 100%, of remaining active. This
turns customer monitoring from reactive, arbitrary labelling into a precise, risk-ranked engine for strategic loyalty
decisions.

### Recency, Frequency and the Dimming Light
To calculate an individual's activity likelihood, two behavioural measures are taken from the raw transaction logs.
Recency is the time elapsed since the customer's latest purchase, an immediate pulse of current activity.
Frequency is the total number of past purchases, a measure of habit and the depth of the relationship. Plotting
recency against frequency makes a two-by-two matrix that sorts customers by risk. A short gap since the last
purchase with high frequency marks highly engaged, loyal customers. A long gap with low frequency flags likely
churners (the transcript says "churn bias"). A long gap with high frequency signals an at-risk customer in decline.
A short gap with low frequency is a new, untested account. A customer's state is dynamic. As days pass without a
purchase, the recency counter rises automatically, driving a steady fall in the estimated activity likelihood. Think
of recency as a dimming light: each new purchase resets recency to zero and restores full brightness, while a long
silence slowly lowers the chance of a return. Take a customer who bought twice a month for a year but has been
silent for 15 weeks. A naive model labels them churned. But their high historical frequency offsets the silence,
giving a 65% activity probability. Churn models balance recency against frequency, recognising that highly loyal
buyers often pause without leaving the brand.

## Churn Analysis
> *EXPECTED VA LUE , MARKETINGBANDSANDTHECHURN LO OP*
Expected value and where to spend                                                                    A diagnostic and a loop
expected value = potential value × activity probability                                                 Churn rising from 35% to 42%
while purchase frequency stays stable: the recency distribution
has shifted, which points to outside competitive pressure or
Potential value                        Activity probability                      Expected value
friction in the buying interval, not falling loyalty
$500                                   80%                                       $400
$500                                   30%                                       $150
instead of giving all past buyers full future value, weight each by the
1 transaction histories give recency and frequency
likelihood that they are still active
Marketing by probability band                                  2 these give each customer's activity probability
above 70%
3 probabilities drive the segment's intervention
standard, low-cost marketing
30% to 70%                                                                                        4 monitor activity after the campaign and recalculate
intensive re-engagement: recovery is highly probable
below 30%                                                                                                       it is a continuous loop that also updates lifetime value forecasts and
automated win-back offers, only when value exceeds the cost                                                           resource allocation across the whole customer life cycle
the video's opening: hundreds of subscribers with no activity in 90 days
*Figure 6.2 The $500, 80% and 30%, the bands above 70%, from 30% to 70% and below 30%, the 35% to 42% diagnostic and the loop are the*
video's; the $400 and $150 recompute.

### Expected Value and Where to Spend
Probability estimates also change lifetime value. Instead of giving all past buyers their full future value, expected
value equals potential value times activity likelihood. A customer with $500 of potential value and an 80% activity
probability has an expected value of $400; if the probability falls to 30%, the expected value falls to $150.
Grouping customers by activity probability makes marketing spend more efficient. Customers with a high
likelihood, above 70%, receive standard, low-cost marketing. Customers at moderate risk, between 30% and 70%,
justify intensive re-engagement campaigns, because recovery is highly probable. Customers with a low likelihood,
below 30%, receive automated win-back offers only when their potential value exceeds the cost of the
intervention, which maximises the overall return on investment. Beyond predicting individuals, churn analysis is
also a diagnostic tool for the whole base. If an e-commerce platform sees churn rising from 35% to 42% while
purchase frequency stays stable, breaking the data down shows an upward shift in the recency distribution. This
points to outside competitive pressure or friction in the buying interval, and not to falling customer loyalty.
Effective churn management is a continuous loop. Transaction histories give recency and frequency measures,
which give each customer's activity probability. These probabilities decide the intervention for each segment and
update the lifetime value forecasts.
Continuous monitoring tracks activity after each campaign and recalculates the probabilities, so that resources go
where the data say they should across the whole customer life cycle.
◈ KEY IDEA
Binary rules create misleading cliffs for inactive accounts, whereas continuous probabilities capture real customer
behaviour. Inactivity lowers the activity likelihood over time, strong purchase frequency cushions that fall,
multiplying potential revenue by activity probability gives expected value and this directs loyalty spending towards
moderate-risk customers.

## Churn Analysis
⚠ COMMON PITFALL
Labelling a customer churned at an arbitrary number of weeks, or spending the same on every inactive account
regardless of expected value.
◎ EXAM POINTER
Compute recency and frequency, estimate each customer's activity probability, multiply by potential value, place the
customer in a band (above 70%, 30% to 70%, below 30%) and act on the band.
◍ IN PRACTICE
A loyal customer silent for 15 weeks still had a 65% chance of being active, so writing them off would have wasted
value.
QUICK RECAP · TOPIC 6
Churn rate = 1 − loyalty rate: a 60% loyalty rate means 40% churn.
A 12-week cut-off treats 11 and 12 weeks as different worlds: use a continuous activity probability instead.
Recency is time since the last purchase and frequency is purchase count; a high frequency cushions a long silence
(65% for the 15-week case).
Expected value = potential × probability: $500 at 80% is $400 and at 30% is $150.
Bands: above 70% standard marketing; 30% to 70% intensive re-engagement; below 30% win-back only if value
exceeds cost.

### Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO           What you should now be able to do                                              Where it was covered
1          Understand the concepts of customer profiling, customer segmentation           Topics 1 to 4 and 6 · Figs 1.1 to
and customer churn                                                             4.2, 6.1, 6.2
2          Apply appropriate statistical techniques to conduct a customer                 Topics 2 to 6 · Figs 2.1 to 6.2
segmentation and churn analysis

### The Module in Brief
Treating all buyers identically wastes valuable resources. Profiling organises raw data to reveal distinct customer
habits, and it combines demographic, preference and purchase records into one model: a vector that captures the
whole of a customer's activity. Descriptive profiles feed distinct segments, and these groups then drive
automated, personalised retail offers. Direct surveys often capture unrealistic demands, whereas evaluating
concrete trade-offs shows what buyers truly value. Dummy variables represent distinct product features,
regression models give a numerical weight for each attribute and grouping similar customer vectors reveals
natural market segments, so that businesses can tailor product tiers and prices. Uniform marketing overlooks
customer differences. Preference vectors quantify individual choices to capture true market diversity, short
geometric distances show similar preferences and clustering algorithms group the nearest neighbours around
central anchor points, while the average cluster attributes reveal distinct buyer types and tailored pricing and
promotions follow. Single purchases show only a fraction of a buyer's value.
WEEK 12 · CONSOLIDATION
Customer lifetime value measures cumulative earnings over time, future cash flows decay through churn and
financial discounting, a scalar multiplier compresses the periods into the total and the metric sets the highest
viable acquisition spend and justifies financial investment in loyalty programmes. Single values hide the natural
variation in customer behaviour, probability distributions reveal the true operating risk and Markov state
transitions model evolving purchase journeys, while repeated computational runs create stable empirical
histograms and comparing outcome distributions quantifies downside loss and upside gain, so leaders can fund
initiatives with statistical confidence. Binary rules create misleading cliffs for inactive accounts, continuous
probabilities capture genuine customer behaviour much better, inactivity naturally lowers the activity likelihood
over time and strong purchase frequency helps cushion the loss, and multiplying potential revenue by activity
probability gives expected value, which directs loyalty investment towards moderate-risk customers.
The Module Summary adds the applied picture. Learners saw how to identify customer groups from underlying
preference similarities, how to compare preferences across segments to personalise offers, how to estimate the
cumulative value of individual customers, how to measure the financial effect of higher loyalty and lower churn,
how to value customers when future buying is uncertain and how to judge whether a customer will stay active or
become inactive. Four principles should guide the work. Cluster analysis groups customers by shared purchasing
traits or underlying product preferences, and distinct segments let retailers design customised products, tailored
promotions and data-backed campaigns. Customer lifetime value estimates the long-term net profit over a
customer's whole relationship with a brand; higher loyalty and lower churn directly raise the total expected value
of the base, and different lifetime value formulations should be chosen to fit the business model and the data
available.
Modelling customer dynamics over time means handling random customer activity and state transitions: Monte
Carlo simulation lets analysts simulate thousands of possible futures and judge expected customer value under
real uncertainty, and Markov chains show how customers move between active, at-risk and churned states.
Recency and frequency give immediate diagnostic signals of whether a customer is likely to stay active. Churn is,
by definition, one minus the loyalty rate, so any rise in churn sharply reduces the future value of the customer
base. Customer analytics lets retailers identify high-value loyal customers alongside at-risk ones, which directly
informs proactive loyalty action.
THEMODULE AT AGLANCE
From raw customer data to value-based decisions
Profile                          Segment                                        Value                        Risk
five data dimensions;            conjoint part-worths and                       lifetime value from       simulation, Markov states
profiling describes,              K-means clusters of                         profit, loyalty rate and    and churn probabilities
segmentation groups                    preferences                                 discount rate
customers differ: treating them alike wastes capital and hides the upside
Analytics turns customer data into marketing and loyalty decisions
Figure M1 Profile, segment, value and risk: four steps from raw customer data to value-based decisions.
WEEK 12 · CONSOLIDATION
Glossary and Self-Check
Term                                   Definition                                                                    Topic
Activity probability                   The calculated chance, from 0 to 100%, that a customer is still active        6
Attribute and level                    A product feature, and the specific variants it can take                      2
Bernoulli distribution                 A distribution for yes-or-no events such as buy or leave                      5
Centroid                               The mean preference profile of all customers in a cluster                     3
Churn rate                             The share of customers lost: one minus the loyalty rate                       4, 6
Conjoint analysis                      Inferring preferences from customers' rankings of complete product profiles   2
Customer lifetime value                The expected net profit over the whole customer relationship                  4
Term                                   Definition                                                                    Topic
Customer profile                       A vector of demographic, psychographic, behaviour, preference and response    1
data
Dummy variable                         A 1-or-0 indicator for an attribute level                                     2
Euclidean distance                     The square root of the summed squared differences between two vectors         2, 3
Expected value                         Potential value multiplied by activity probability                            6
Frequency                              The number of past purchases                                                  6
K-means                                A clustering method that groups customers around moving centroids             3
Loyalty rate                           The share of customers who stay active from one period to the next            4, 6
Term                                   Definition                                                                    Topic
Markov chain                           A model of moves between states, with fixed transition probabilities          5
Memoryless property                    The next state depends only on the current state                              5
Monte Carlo simulation                 Re-running a model thousands of times with random inputs                      5
Part-worth utility                     The rating points a feature level adds to a baseline                          2
Recency                                The time since a customer's latest purchase                                   6
Utility swing                          The highest part-worth minus the lowest within an attribute                   2
Value multiplier                       (1 + d) ÷ (1 + d − r): profit times this gives lifetime value                 4
WEEK 12 · CONSOLIDATION

### Self-Check
Ungraded practice. Answer from memory first, then check.
**Q1.** Name the five data dimensions of a customer profile and say how profiling differs from segmentation.
> Demographic, psychographic, purchase behaviour, preferences, response behaviour. Profiling describes the base; segmentation
> groups similar customers.
**Q2.** Why does conjoint analysis give better segments than a direct survey?
> It reveals preferences through trade-offs. Surveys give stated preferences, where every feature is called essential.
**Q3.** The soap has 4 attributes with 2 levels each. How many profiles and how many dummies per attribute?
> 24 = 16 profiles; one dummy per attribute. An attribute with L levels needs L − 1 dummies.
**Q4.** Price swing is 2.7625 of a total swing of 6.525. Find its importance, and the net effect of shea butter (+1.8375) with a
> rise from ₹15 to ₹20.
> 42.34%, and −0.925. 2.7625 ÷ 6.525; 1.8375 − 2.7625.
**Q5.** Find the distance between A (−0.8, 0.2, 0.1) and B (−0.7, 0.3, 0.2).
> About 0.17. The square root of 0.01 + 0.01 + 0.01 = 0.03.
**Q6.** In the K-means demonstration, why normalise, and what does Solver minimise?
> Normalising stops rupees swamping visits. Solver minimises the total of the minimum distances, by moving the centroids between
> 0 and 1.
**Q7.** Profit is $300 a year, the loyalty rate 80% and the discount rate 10%. Find the multiplier and the lifetime value.
> 3.67 and $1,100. 1.10 ÷ (1.10 − 0.80); 300 × 3.67.
**Q8.** What is the multiplier at a 90% loyalty rate, with a 10% discount rate, and what does it show?
> 5.50. Small loyalty gains give large, non-linear gains in lifetime value (2.75 at 70%, 3.67 at 80%).
**Q9.** State the four steps of a Monte Carlo simulation and why many runs are needed.
> Define, assign distributions, run, analyse. One run is one plausible path; 10,000 runs stabilise the mean, median and tail risk.
**Q10.** A customer has $500 of potential value and a 30% activity probability. Find the expected value and the marketing
> action.
> $150. Below 30% to 70%: it is at the edge of intensive re-engagement; at or under 30% use automated win-back only if value
> exceeds the cost.
