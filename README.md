# Likelihood Log

A blog on data science, quantitative finance, and all that.

## Publish a post

1. Create the Jupyter Notebook `title-of-your-post.ipynb` in the folder `posts`.
2. You can work on it by starting the notebook in the terminal, `$ jupyter notebook`.
3. When you are happy, run in the terminal `& "C:\Users\KX6629\AppData\Local\Programs\Quarto\bin\quarto.cmd" preview`. This will create a html with the same name in the folder `docs/post`, and launch a preview of the blog. Note that plotly figures might not be interactive in the preview.
4. If you are satisfied, run in the terminal `& "C:\Users\KX6629\AppData\Local\Programs\Quarto\bin\quarto.cmd" render --execute`.
5. Finally, commit (remember to add the new files to the commit) and push: github pages will automatically deploy the new version.