import imageio.v3 as iio

filenames = ['jack1.png', 'jack2.png']
images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('jack.gif', images, duration = 500, loop = 0)