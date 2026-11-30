# Crime in the Windy City

Amanda Song

## Goal

My current goal is to analyze long-term crime trends in Chicago and how the counts of various crime types have differed across neighborhoods over the years. My goal has remained the same since the proposal, as I seek to visualize these changes through the planned charts and choropleth map.

## Data Challenges

I am currently using the actual dataset for my visualizations and am not facing data challenges. The main dataset that this project uses is rather clean, and additional processing has been completed to handle null values and filter for rows or columns relevant to the data. Additional datasets have also been joined to provide more information and match the relevant geographical data.

## Walk Through

### Chart 1: Count of crime incidents by crime classification over the years
![alt text](draft-walkthrough/walkthrough_1.1.png)

As the user scrolls through this section, there will be text boxes that pop up (scrollytelling), with the chart changing based on the content in the text boxes. The user can hover over the stacks to view the year and counts.

First story of this section: 
![alt text](draft-walkthrough/walkthrough_1.2.png)

Second story of this section that focuses specifically on Violent crimes:
![alt text](draft-walkthrough/walkthrough_1.3.png)

Thereafter, the full chart will appear, allowing the user to interact with the chart.
![alt text](draft-walkthrough/walkthrough_1.4.png)
Interactive elements are as follows:
1. As the user hovers over the stacks, a border will appear for the specific stack hovered, with text of the year and counts appearing at the top-right of the chart. Counts include the total count of crime incidents for that year, and the count of crime incidents for that category being hovered. 
2. The user may also click a specific category in the legend, which will bring the relevant stacks into focus by reducing the opacity of the other stacks and other legend items.

For example, the following chart will appear if the user clicks "Others" in the legend, and hovers over the 2019 stack.
![alt text](draft-walkthrough/walkthrough_1.5.png)

### Chart 2: Count of violent crime incidents by violent crime type over the years
The chart defaults to "Total" violent crime incidents when the user first lands on this section. 
![alt text](draft-walkthrough/walkthrough_2.1.png)

As the user scrolls through this section, there will be text boxes that pop up (scrollytelling), with the chart changing based on the content in the text boxes. The earlier chart also shows the first story of this section.

Second story of this section:
![alt text](draft-walkthrough/walkthrough_2.2.png)

Third story of this section:
![alt text](draft-walkthrough/walkthrough_2.3.png)

Fourth story of this section:
![alt text](draft-walkthrough/walkthrough_2.4.png)

Thereafter, the full chart will appear, allowing the user to interact with the chart.
![alt text](draft-walkthrough/walkthrough_2.5.png)

Interactive elements are as follows:
1. The user may click the buttons to select the preferred subset of violent crime incidents for the line chart, with the chart defaulted to "Total". The button of the selected category will have bold font and grey background. 
2. As the user hovers over the line, text of the year and counts will appear at the top-right of the chart.

For example, the following chart will appear if the user clicks the "03 - Robbery" button, and hovers over the 2021 part of the line.
![alt text](draft-walkthrough/walkthrough_2.6.png)

### Chart 3: Distribution of number of crimes across geographic areas
This is an exploratory chart for the user to observe crime trends based on the specified fields. The map defaults to the year 2025, and Homicide as the primary type. Optional dropdowns include "Secondary type" and "Domestic".
![alt text](draft-walkthrough/walkthrough_3.1.png)

Interactive elements include:
1. Input fields which the user can use to customize data represented by the map. These include a year slider, dropdown of crime types (both primary and secondary), and a dropdown of whether the crime is a domestic incident.
2. Text of the neighborhood and count of crime incidents for that neighborhood which appear based on where the user hovers over on the map.
3. Reset map zoom which automatically fits the map to the Chicago neighborhoods.

For example, the following map will appear if the user filters for Burglary as primary type, Forcible entry as secondary type, and hovers over the Woodlawn neighborhood.
![alt text](draft-walkthrough/walkthrough_3.2.png)

## Questions

I don't really have questions for now. I'm still working on improving the charts and website, with plans for the following:
1. Update css to clean up formatting (margin, padding, colors, etc.)
2. Update css to make webpage more adaptable to different devices (e.g., phone vs. computer), formats (page size, page zoom)
3. Think about whether there are more compelling stories or visualizations to fit the stories (e.g., only highlighting certain years in the chart for post-pandemic focus, adding a line or highlight for post)
4. Organize folders, clean code
