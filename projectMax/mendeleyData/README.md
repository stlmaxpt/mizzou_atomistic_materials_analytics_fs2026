Here's a roadmap of the stuff I did: (not AI generated) so the big jupyter file is final_project.ipynb. As long as that exists
and has steels.xlsx in a folder with it, it should run just fine. My conda env is likely set up a little differently, so that may have to
be updated if you care to run it. It takes maybe 20 minutes to run with GPU enabled, so not terrible if you're testing it. The entire thing is in a folder called mendeleyData, which is just a relic of the folder that I created to intially look at this dataset, and then that turned into the entire project. All of the results, 
more than what appears in the report are in the folders. They were updated to reflect different\
parts of experimentation, but the chronological order is: \
steel_baseline_results\
steel_mlp_experiments\
encoder_results\
steel_figures\
inverse_design_results\
There are a bunch of figures and csvs in these things that were generally used and referenced later in the notebook. I have GPT
organize data like this so testing runs involve reading a csv instead of retraining a model or something, so I unilaterally instruct GPT to
save stuff. There's also a bunch of stuff from early testing, and it's probably irrelevant. If I was pushing this to a public git for publication, it would be cleaned up, but for now I think the readme suffices
-Max