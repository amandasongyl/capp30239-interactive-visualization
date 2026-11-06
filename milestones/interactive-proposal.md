# Amanda Song

## Description
Crime in Chicago is said to have generally decreased over the years, placing it outside of the top 10 major US cities for crime rates per capita. However, it often leads the rankings of the total (raw) number of annual homicides. Part of this is due to its large population, yet, when compared to New York City (NYC), it has consistently recorded significantly higher numbers of homicides and shootings despite NYC having a population that is around three times larger. 

Through this project, I seek to provide a better understanding of how long-term crime trends have changed in Chicago and how the counts of various crime types have differed across neighborhoods over the years.


## Technical Plan
I plan to go with Option B: Dynamic Ensemble, as I hope to have a deliverable that serves both a storytelling function (through the first two charts), as well as an exploratory function (through the last chart which is a choropleth map).

The first two charts aim to provide a user with a better understanding of crime trends since 2001, with the first focusing on overall crime counts, and the second focusing specifically on violent crime counts. As the user scolls through parts of the page where the graphs are located, I hope to add in dynamic text boxes that may help the user build context or which includes any interesting insights. Ultimately, the user will land at the choropleth map, which is an exploratory chart for the user to select fields of interest and compare them across geographic areas.

I plan to use Altair to build the basic chart logic, and a mix of HTML, CSS, and D3 to get the level of interactivity that I envision in the mockup. I am not really sure whether I will be able to implement all the planned effects within the next few weeks (and do not really know yet if there are other libraries that I may need apart from what has been covered in class), but will try to make it interactive and interesting as much as I can. 

Content and pieces that I plan to draw inspiration from include:
1. [Scrollytelling, with charts changing colors and including breakdowns based on which part of the article the user is scrolling](https://www.channelnewsasia.com/interactive/singapore-budget-2026-past-decade-trends/)
2. [Dynamic content on charts that change depending on simple clicks to include/exclude certain categories](https://data.gov.sg/datasets/d_8b84c4ee58e3cfc0ece0d773c8ca6abc/view)
3. [Interactive choropleth map with a year slider and different input fields (e.g., crime type, domestic)](https://chicagohealthmap.com/data?disease=hypertension&geographicUnit=CENSUS_TRACT&timePeriod=2024)


## Mockup

### Chart 1: Count of crime incidents by crime classification over the years
![](proposal-mockup/mockup_chart1.png)

Planned interactive elements include:
- Text box that pops up as the user scrolls through, with the chart changing based on the content in the text box
- Tool tips of counts when the user hovers over the bars (total count + count of individual categories)
- Focus on specific stacks of the chart based on what the user clicks (e.g., clicking on "Violent" will reduce the saturation of the other colors so the focus is on "Violent")

### Chart 2: Count of violent crime incidents by violent crime type over the years
![](proposal-mockup/mockup_chart2.png)

Planned interactive elements include:
- Text box that pops up as the user scrolls through, with the chart changing based on the content in the text box
- Tool tips of counts when the user hovers over the line
- Different line charts and y-axis label based on the category the user clicks

### Chart 3: Distribution of number of crimes across geographic areas
![](proposal-mockup/mockup_chart3.png)

Planned interactive elements include:
- Input fields which the user can use to customize data represented by the map (e.g., year slider, dropdown of crime types)
- Tool tips of area name and counts when the user hovers over the map

TBD:
- Geographic unit picked (district, ward, community area, or more informally, [neighborhoods](https://data.cityofchicago.org/Facilities-Geographic-Boundaries/Boundaries-Neighborhoods/bbvz-uum9)) -- I'm leaning towards neighborhoods as this is probably the most relatable to users

Note: Chicago Police Department has a [CLEARMAP application](https://gis.chicagopolice.org/) that allows for interactive visualizations of crime in Chicago, with the aim of raising awareness of crimes in the city. The key difference between their map and the choropleth I am proposing (apart from differences in interactivity and visuals) is that theirs focuses more on immediate trends (various intervals in the past year), while mine focuses on comparisons across years


## Data Sources

### Data Source 1: City of Chicago Crimes Dataset 

URL: https://data.cityofchicago.org/Public-Safety/Crimes-2001-to-Present/ijzp-q8t2/about_data

Size: 2,164,542 rows, 12 columns 
- Number of rows has been obtained after filtering for "Arrest" indicated as True, and non-null latitude and longitude
- Columns dropped from original dataset include: Case Number, Block, Primary Type, Description, Location Description, X Coordinate, Y Coordinate, Year, Updated On, Location

Description: This dataset, published by the City of Chicago, has been provided by the Chicago Police Department and includes reported crime incidents in Chicago. Data include the date of the incident, incident type, whether an arrest was made, whether the incident was domestic-related, and location of the incident. These fields allow for analysis on how the number and types of incidents have changed over time, and if certain neighborhoods are more vulnerable to specific types of crime.
- I'm currently still exploring the dataset (cleaning, preliminary counts by crime type) but will round back with any interesting insights 


### Data Source 2: Chicago Police Department Illinois Uniform Crime Reporting (IUCR) Codes

URL: https://data.cityofchicago.org/Public-Safety/Chicago-Police-Department-Illinois-Uniform-Crime-R/c7ck-438e/about_data

Size: 434 rows, 5 columns

Description: This dataset contains the list of IUCR codes, which are codes that the Chicago Police Department uses to classify criminal incidents. This dataset is planned to be joined with the dataset from Data Source 1 to categorize the incidents into clear primary types (e.g., homicide, assault, narcotics) and potentially more granular secondary types for further analysis.


### Data Source 3: Chicago Neighborhoods Boundaries

URL: https://data.cityofchicago.org/Facilities-Geographic-Boundaries/Boundaries-Neighborhoods/bbvz-uum9

Size: 98 rows, 4 columns

Description: This dataset contains the boundaries of Chicago neighborhoods, which can be spatially matched to individual points from Data Source 1 to analyze crime counts in various neighborhoods.


## Questions

1. Do you think it will be alright to show raw counts in the choropleth map (without normalizing for population) if I'm using Chicago neighborhoods? I believe neighborhoods may be more relatable to users (who may not know their district, ward, or community area), but the downside is that neighborhoods may not be classified in a way where each neighborhood has similar population numbers (e.g., in comparison to wards where the population across wards is roughly similar) and will also not have population data across the years (hence normalization may be difficult).