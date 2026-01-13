###### Part 2: Reasoning-Based Questions (Write-up)

###### Write your answers clearly in your own words. Each answer should be 4–6 sentences.

###### 

**Q1: Choosing the Right Approach**

**You are tasked with identifying whether a product is missing its label on an assembly line. The products are visually similar except for the label.**

###### Q: Would you use classification, detection, or segmentation? Why? What would be your fallback if the first approach doesn’t work?



*Answer 1: For this assignment, the goal is to check whether the label exists at a specific location on the product, which is why, I would go forward with Detection because it allows the model to both find the label and confirm if it is there or not. I wouldn't pick Classification and Segmentation as Classification would only tell us if the label exists in the image or not, it won't tell us the location of the label, for Segmentation, it is not necessary here because we don't need extremely precise label boundaries. However, if Detection doesn't perform well, I would choose Classification on some regions of the image where the label might be present.*







Q**2: Debugging a Poorly Performing Model**

**You trained a model on 1000 images, but it performs poorly on new images from the factory.**

###### Q: Design a small experiment or checklist to debug the issue. What would you test or visualize?



*Answer 2: A model can perform poorly due to a number of reasons, I would try and rule out all the possible causes:*

*1) I would compare the model's predictions on training data and new data to check for overfitting.*

*2) I would check if the quality of the images are causing problems: if the angle, quality, lighting or background differ from the training data*

*3) I would also look at the confidence scores of the model to check if the model is unsure or confident in wrong predictions.*

*4) Then, I would test performance on small subsets of data to identify patterns in failures, if any.*







**Q3: Accuracy vs Real Risk**

**Your model has 98% accuracy but still misses 1 out of 10 defective products.**

###### Q: Is accuracy the right metric in this case? What would you look at instead and why?



*Answer 3: We know that performance metrics are evaluated on the basis of the objective of the model, in this case, false negatives are more dangerous than false positives which is why, I would propose Recall as the correct measure for the defective class. Accuracy is not ideal because missing defective products has a real world cost, where minimizing missed defects is more important than having high accuracy. Precision- recall tradeoffs is better than accuracy. Apart from this, I would also look into confusion matrices to understand different errors.*







<b>Q4: Annotation Edge Cases</b>

<b>You’re labeling data, but many images contain blurry or partially visible objects.</b>

###### Q: Should these be kept in the dataset? Why or why not? What trade-offs are you considering?



*Answer 4: Keeping the goal of why I built this model in mind i.e. building a safety compliance system for the real world, I think that blurry or partially visible objects should be kept as they constitute a large proportion of real world images and videos where the quality of the data isn't always guaranteed, which allows the model to learn and work with real world imperfections. But, too many low quality samples can confuse the model resulting in poor performance; so I would keep a balanced approach by keeping some edge cases and ensuring they are labeled consistently.*

