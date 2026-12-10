# Sources and Limitations

## Company revenue data
The company comparison uses approximate gaming-business revenue in USD billions and identifies the fiscal period for each company. These are approximate conversions and the periods/accounting scopes are not identical, so this is an educational comparison rather than a strict like-for-like financial ranking.

- **Tencent FY2025:** Tencent reported RMB164.2 billion in domestic games revenue and RMB77.4 billion in international games revenue for the year ended 31 December 2025. These sum to RMB241.6 billion. Official FY2025 results: https://static.www.tencent.com/uploads/2026/03/18/c5a080d9b669f63b4e55182acee96bc2.pdf
- **Sony FY2026:** Sony reported Game & Network Services segment sales of JPY4,570.053 billion to external customers for the year ended 31 March 2026. Official annual report: https://www.sony.com/en/SonyInfo/IR/library/FY2025_20F_PDF.pdf
- **Microsoft FY2026:** Microsoft's annual report reports Xbox revenue of USD21.790 billion for the year ended 30 June 2026: https://www.microsoft.com/investor/reports/ar26/
- The USD estimates in `companies.csv` are rounded approximate conversions used to make one simple chart. Exchange rates and business segment definitions can affect comparisons.

## Game portfolio and popularity evidence
- Tencent FY2025 results mention games including Delta Force, Honor of Kings, Peacekeeper Elite, VALORANT, Supercell games and PUBG MOBILE: https://static.www.tencent.com/uploads/2026/03/18/c5a080d9b669f63b4e55182acee96bc2.pdf
- Tencent Games: https://www.tencent.com/products/tencent-games/
- PlayStation Studios: https://www.playstation.com/en-us/corporate/playstation-studios/
- PlayStation Store's top downloads of 2025: https://blog.playstation.com/2026/01/14/playstation-stores-top-downloads-of-2025/
- 2025 most-played Xbox games list: https://www.trueachievements.com/news/most-played-xbox-games-2025 (published 29 December 2025; based on gameplay data from a sample of more than 3.1 million Xbox accounts).

## Important limitations
1. The 45 game rows are a curated sample of notable games associated with the three companies. They are not an official, comparable worldwide top-15 ranking for each company.
2. The games have different release years, platforms and monetization models.
3. Popularity measures differ by platform. A 2025 Xbox gameplay-list position is not comparable to a PlayStation download chart or a company's mobile-game revenue.
4. The scatter chart includes only selected Microsoft games with a numeric position in the cited 2025 Xbox list. It is not a cross-company ranking.
5. The line chart counts selected games in this sample by release year. It does not show sales, downloads or actual market growth.
6. The correlation is calculated on only a small selected subset of ranked Microsoft games. It is for demonstrating the EDA method, not for making a broad gaming-industry conclusion.
7. Company gaming revenue periods and segment definitions differ, and values are approximate USD conversions. Revenue is not profit.
8. `games.csv` and `companies.csv` are manually assembled teaching datasets, not live APIs. Check the linked sources before making detailed claims in a formal presentation.
