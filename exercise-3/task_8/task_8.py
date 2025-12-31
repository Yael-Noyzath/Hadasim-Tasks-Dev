import numpy as np
from PIL import Image
import matplotlib.pyplot as plt


image_path = r"C:\Users\yael9\OneDrive\שולחן העבודה\Tasks\exercise-3\task_8\my_image.png"
img = Image.open(image_path)

##arr NumPy
img_array = np.array(img)

R = img_array[:, :, 0].flatten()  # אדום
G = img_array[:, :, 1].flatten()  # ירוק
B = img_array[:, :, 2].flatten()  # כחול

#יוצר לי מערך לכל צבע
#מספר הפיקסלים שיש להם ערך בצבע מסוים
bins = 256
hist_R, _ = np.histogram(R, bins=bins, range=(0, 255))
hist_G, _ = np.histogram(G, bins=bins, range=(0, 255))
hist_B, _ = np.histogram(B, bins=bins, range=(0, 255))

#יצירת החלון של הגרף
plt.figure(figsize=(10, 5))
#ציור הגרף עבור כל צבע
plt.plot(hist_R, color='red', label='Red')
plt.plot(hist_G, color='green', label='Green')
plt.plot(hist_B, color='blue', label='Blue')
#כותרות
plt.title("RGB Histogram")
plt.xlabel("ערך פיקסל (0-255)")
plt.ylabel("מספר הפיקסלים")
plt.legend()
plt.show()