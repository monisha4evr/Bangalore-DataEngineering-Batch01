with open("rose.jpg",'rb') as f:
   data=f.read()

with open("rose_img123.jpg",'wb') as fb:
   fb.write(data)