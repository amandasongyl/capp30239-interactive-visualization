# Crime in the Windy City

Amanda Song

## Goal

My current goal is to analyze long-term crime trends in Chicago and how the counts of various crime types have differed across neighborhoods over the years. My goal has remained the same since the proposal, as I seek to visualize these changes through the planned charts and choropleth map.

## Data Challenges

I am currently using the actual dataset for my visualizations and am not facing data challenges. The main dataset that this project uses is rather clean, and additional processing has been completed to handle null values and filter for rows or columns relevant to the data. Additional datasets have also been joined to provide more information and match the relevant geographical data.

## Walk Through

{Walk us through an interaction, either in words and pictures or you can record a quick 2-3 minute video.}
### Chart 1: Count of crime incidents by crime classification over the years
![](proposal-mockup/mockup_chart1.png)

As the user scrolls through this chart, there will be a text box that pops up, with the chart changing based on the content in the text box. 

Thereafter, the full chart will appear. Interactive elements are as follows:
1. As the user hovers over the stacks, a black border will appear for the specific stack hovered, with text of the year and counts appearing at the top-right of the chart. Counts include the total count of crime incidents for that year, and the count of crime incidents for that category being hovered. 
2. The user may also click on a specific category in the legend, which will bring the relevant stacks into focus by reducing the opacity of the other stacks and other legend items.

### Chart 2: Count of violent crime incidents by violent crime type over the years
![](proposal-mockup/mockup_chart2.png)

As the user scrolls through this chart, there will also be a text box that pops up, with the chart changing based on the content in the text box. 

Thereafter, the full chart will appear. Interactive elements are as follows:
1. The user may click on the buttons to select the preferred subset of violent crime incidents for the line chart, with the chart defaulted to "Total". The button of the selected category will have bold font and grey background. 
2. As the user hovers over the line, text of the year and counts will appear at the top-right of the chart.

### Chart 3: Distribution of number of crimes across geographic areas
![](proposal-mockup/mockup_chart3.png)

As this is an exploratory chart for the user to observe crime trends based on the specified fields, interactive elements include:
1. Input fields which the user can use to customize data represented by the map. These include a year slider, dropdown of crime types (both primary and secondary), and a dropdown of whether the crime is a domestic incident.
2. Text of the neighborhood and count of crime incidents for that neighborhood which appear based on where the user hovers over on the map.

## Questions

Include plans?
{Numbered list of questions for course staff, if any.}

1. 
2. 