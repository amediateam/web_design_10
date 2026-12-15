// Synthetic fixtures, not production data.
export const regions=['North America','South America','Europe','Africa','Asia','Oceania'];
export const destinations=regions.map((region,i)=>({region,id:i+1,title:['Coastal city break','Mountain weekend','Museum trail','Desert adventure','Food markets','Island retreat'][i]}));
export const modes=['Trip','Guide','Event'];
export const featureItems=['Chat-based planning','Travel preferences','Community','Maps and navigation','Saved places','Travel history','Personal recommendations'];