# Expected Goals model

### Jonah Cran

This is a python project with the goal of reading data and getting my own xG (expected goals) value  
from it. xG uses data to try to estimate how likely a shot was to result in a goal.  
<br>
xG can use as many or as few stats as deemed necessary to do so, the main statistic being the location  
of the shot. The goal of this project is to get my own xG calculation using stats that I think  
may be worth factoring in.


- Uses StatsBomb (https://github.com/hudl/open-data) as the database for stats


First draft: Uses a grid of 2x2 squares and uses shots taken from each square to find the chance of scoring  
from that square