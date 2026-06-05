# Step 1 : Importing Libraries required for the analysis
import pandas as pd

#Step 2: Store the file in the project directory ,it can be directly called
df =pd.read_csv('bollywood.csv')

#Lets read first few rows to check the data loaded
print(df.head())

#Q1:Total number of records in the file. We can use the shape attribute and check using index 0
print(df.shape[0])
# we can see 149 records present

#Q2:Number of movies released in each slot time
#we do have the column release time, we will use value_counts() function
print(df.ReleaseTime.value_counts())

#Q3: Which genere has the highest number of releases during festivals
# we will first clean the spaces from Genere column, then apply the filter condition along with value_counts
df.Genre =df.Genre.str.strip()
print(df)
Festive_season =df[df.ReleaseTime =='HS'].Genre.value_counts()
print(Festive_season)

#Q4: How many movies in each genre got released during different times like weekend ,Festivals?
#We can get those counts using the crosstab() function from pandas lib
ReleasePerGenre =pd.crosstab(df.Genre,df.ReleaseTime)
print(ReleasePerGenre)

#Q5: Which year had the max movies released?
#Our dataset has a release date column, however we would need to conver it to year using to_datetime() function and get counts
df['Release Date'] =pd.to_datetime(df['Release Date'],format='%d-%b-%y')
#Our converted date data has the whole detail, lets extract date only
df['Year'] =df['Release Date'].dt.year
#Now lets get the count for each year
countYear =df.Year.value_counts().reset_index()
countYear.columns = ['Year', 'Count'] #this is to display the column names as we want
print(countYear)

#Q6:Which month has movies with more then 30 crore or more?
#we have numerical budget value ,we can count using the >=30 condition and extract the month column
#value_counts() function can get us the counts
mnthcnt=df[df.Budget>=30]['Release Date'].dt.month.value_counts().reset_index()
mnthcnt.columns=['Month','Count']
print(mnthcnt)

#Q7:Top 10 flop movies
#we do need Return of Investment calculated using the formula (BoxOfficeCollection – Budget) / Budget
df['ROI'] =(df.BoxOfficeCollection- df.Budget)/df.Budget
print(df)
#sort on ROI to get top 10 flop movies ,we go from lower
worst10=df.sort_values(by='ROI').MovieName[0:10].reset_index()
worst10.columns=['ROI','Movie Name']
print(worst10)

#Q8: Is ROI higher if releae on Festival or long weekent? What is avg ROI by release times?
avgROI =df.groupby(by='ReleaseTime').ROI.mean().reset_index()
avgROI.columns=['ReleaseTime', 'AVGROI']
print(avgROI)

#Q9:Is there a correlation between box offic collection and youtube likes? Is it positive or negative?
corr =df[['BoxOfficeCollection','YoutubeLikes']].corr()
print(corr)

#q10: which genre of movies typicaly sees more Youtube Views?Draw boxplot for each genre of movies
import seaborn as sns
sns.boxplot(data =df,x='Genre', y='YoutubeViews')
#Action Genre has the highest views.

#Q1Which of the varaiables among Budget, BoxOfficeCollection, YoutubeView, Like and Dislikes are highly corelated?
corr = df[['Budget', 'BoxOfficeCollection', 'YoutubeViews', 'YoutubeLikes', 'YoutubeDislikes']].corr()
sns.heatmap(corr, annot=True)

#Q12. During 2013−2015 period, highlight the genre of movies and their box office collection? Visualize with best fit graph.
sns.barplot(data =df, x='Year', y='BoxOfficeCollection',hue='Genre' )

#Q13. During 2013−2015, find the number of movies released in every year. Also, visualize with best fit graph.
yearly_release =df.Year.value_counts()
print(yearly_release)
sns.countplot(data=df,x='Year')


#Q14. Find the distribution of movie budget for every Genre.
sns.displot(data=df, x='Budget',kind='kde',hue='Genre')

#Q15. During 2013−2015, Visualize the number of YouTube likes and YouTube dislikes every year. Also, visualize with best fit graph
df.groupby(by='Year').YoutubeLikes.sum()
df.groupby(by='Year').YoutubeDislikes.sum()
likes = [324180, 710142, 139431]
dislikes = [58156, 104682, 17127]
year = ['2013', '2014', '2015']
compare=pd.DataFrame({'likes':likes,'dislikes':dislikes},index=year)





