# Option A hand-off: NAICS 5416 consulting postings (2,401 unique postings)
Posting counts measure advertisements, not hires.

## Files
- consulting_postings_clean.csv / .parquet: main table, one row per posting ID, no empty key fields
- posting_skills_long.csv, skills_frequency.csv, skill_matrix_top50.csv: skills (normalized, no repeats; 61 skills with >= 30 postings)
- shared_data_dictionary.csv: column definitions

## How gaps were handled
- Pay (20,000-1,000,000 USD/year): 621 reported, 871 read from the description text, 909 filled with a median (title+state, then title, then industry, then overall; groups need >= 5 observed values).
- Hourly, weekly and monthly pay is converted to annual (x2080, x52, x12).
- Experience, education and state: reported, else read from the description, else filled (see *_SOURCE columns).
- Skills are never invented: SKILLS_SOURCE = none_found means no skill in either field or description.

## Important for analysis
- Filter IS_SALARY_IMPUTED == False for pay distributions, pay comparisons and as a modelling target. Filled medians shrink the spread and would make models learn the medians.
- Use ANNUAL_USD for features and counts where a complete column is needed.
