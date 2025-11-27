#1. import library
from sklearn.cluster import KMeans
import pandas as pd
from matplotlib import pyplot as plt

#2. membaca dataset
path = 'D:\kampus\pyth\data_tekanan_darah.csv'
df = pd.read_csv(path, sep=",")

# visualisasi dataset
plt.scatter(df.TEKANAN_DARAH, df['BERAT_BADAN'])
plt.title('Diagram Sebaran Data')
plt.xlabel('Tekanan Darah')
plt.ylabel('Berat Badan')
plt.show()

#3. Clustering dengan K-Means
km = KMeans(n_clusters=2)  # melakukan pengelompokan data menjadi 2 kelompok
y_predicted = km.fit_predict(df[['TEKANAN_DARAH', 'BERAT_BADAN']])

# penambahan kolom “cluster” untuk menampilkan hasil klaster setiap data
df['cluster'] = y_predicted
df.head()
print(df)

# menampilkan nilai centroid
# print(km.cluster_centers_)

#4. Menampilkan histogram cluster
plt.hist(df['cluster'])
plt.title('Histogram Cluster')
plt.xlabel('Cluster')
plt.ylabel('Jumlah Data')
plt.show()

#5. visualisasi hasil clustering dengan scatter plot
df1 = df[df.cluster == 0]
df2 = df[df.cluster == 1]
df3 = df[df.cluster == 2]
df4 = df[df.cluster == 3]

plt.title('Hasil Clustering')
plt.xlabel('TEKANAN DARAH')
plt.ylabel('BERAT BADAN')

plt.scatter(df1.TEKANAN_DARAH, df1['BERAT_BADAN'], color='green')
plt.scatter(df2.TEKANAN_DARAH, df2['BERAT_BADAN'], color='red')
plt.scatter(df3.TEKANAN_DARAH, df3['BERAT_BADAN'], color='black')
plt.scatter(df4.TEKANAN_DARAH, df4['BERAT_BADAN'], color='blue')

plt.scatter(km.cluster_centers_[:, 0], km.cluster_centers_[:, 1],
            color='purple', marker='*', label='centroid')
plt.legend()
plt.show()
