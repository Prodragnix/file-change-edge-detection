import cv2
import numpy as np
import matplotlib.pyplot as plt
def display_image(title,image):
    plt.figure(figsize=(8,8))
    if len(image.shape)==2:
        plt.imshow(image,cmap='gray')
    else:
        plt.imshow(cv2.cvtColor(image,cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.axis('off')
    plt.show()
def edge_detect(image_path):
    image=cv2.imread(image_path)
    if image is None:
        print('ERROR!')
        return
    gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    display_image('Original grayscale image',gray_image)
    print('1 ---> Sobel edge detection')
    print('2 ---> Canny edge detection')
    print('3 ---> Laplacian edge detection')
    print('4 ---> Gaussian smoothing')
    print('5 ---> Median filtering')
    print('6 ---> Original grayscale image')
    print('7 ---> Original image')
    print('8 ---> Exit')
    while True:
        global file
        choice=input('\nEnter your choice.  1-8\n')
        if choice=='1':
            sobelx=cv2.Sobel(gray_image,cv2.CV_64F,1,0,ksize=3)
            sobely=cv2.Sobel(gray_image,cv2.CV_64F,0,1,ksize=3)
            combine_sobel=cv2.bitwise_or(sobelx.astype(np.uint8),sobely.astype(np.uint8)) 
            display_image('Sobel edge detection',combine_sobel)
        elif choice=='2':
            print('Adjust threshold for canny (Default=100,200)')
            lower=int(input('Enter lower threshold:\n'))
            upper=int(input('Enter upper threshold:\n'))
            edges=cv2.Canny(gray_image,lower,upper)
            display_image('Canny edge detection',edges)
        elif choice=='3':
            l=cv2.Laplacian(gray_image,cv2.CV_64F) 
            display_image('Laplacian edge detection',np.abs(l).astype(np.uint8))
        elif choice=='4':
            print('Adjust kernel size for Gaussian blur (MUST BE ODD...default=5)')
            kernel_size=int(input('Enter Kernel size (ODD NUMBER ONLY):\n'))   
            blur=cv2.GaussianBlur(image,(kernel_size,kernel_size),0)
            display_image('Gaussian smooth image',blur)
        elif choice=='5':
            print('Adjust kernel size for Median blur (MUST BE ODD...default=5)')
            kernel_size=int(input('Enter Kernel size (ODD NUMBER ONLY):\n'))   
            blur1=cv2.medianBlur(image,kernel_size)
            display_image('Median filtered image',blur1)
        elif choice=='6':
            display_image('Original grayscale image',gray_image)
        elif choice=='7':
            display_image('Original image',image)
        elif choice=='8':
            print('Thank you for using this application!   Bye!')
            break
        else:
            print('INVALID CHOICE!')
file=input('Enter file full name and location:\n')
edge_detect(file)