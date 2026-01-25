from mlx_lm import load, generate

model, tokenizer = load("mlx-community/Llama-3.2-1B-Instruct-4bit", adapter_path="adapters")
# model, tokenizer = load("mlx-community/Llama-3.2-1B-Instruct-4bit")


prompt = "Context: the judgment of the High Court is set aside subject to the observations D\nmade in our opinions. No orders as to costs.\nH.K. Appeals allowed.\nA DELHI DEVELOPMENT AUTHORITY\nv.\nKANWAR KUMAR MEHTA AND ORS. ETC.\nSEPTEMBER\nB K. RAMASWAMY AND G.B. PATTANAIK, JJ.\nUrban Development\nLand allotted by Delhi Development Authority-Delay in developing\nC the lands due to High Courts stay order on the land acquisition-On equit\nDDA charging escalation at   per annum-High Court ordering escala\ntion to be charged at the same   p.a. the rate of interest which DDA pays\nto unsuccessjitl applicann appea held, escalation charged at\nper annum justified, DDA to adjust the   p.a. interest on the deposits from\nD the date of original draw till the communication of letters of allotment.\nCIVIL APPELLATE JURISDICTION  Civil Appeal No.  of\nEtc.\nFrom the Judgment and order dated   of the Delhi High Court\nE in C.W.P. No.  of\nArun Jately and V.B. Saharya for the Appellant.\nM. Shekhar, Bimal Roy Jad, Devendra Singh, S.M. Garg, N. Shekhar,\nF Ms. Arnita Gupta and Ms. Chandra Kumari for the Respondents.\nThe following Order of the Court was delivered\nDelay condoned.\nG Leave granted.\nWe have heard learned counsel of both sides.\nThe question of law that arises for consideration in these appeals is\nwhether the High Court was right in directing calculation of interest\nH of the escalation charges on the principle of equity?\nD.DA v. K.K. MEHTA\nThe facts of the case are not in dispute. On March   draw of A\nplots was made for allotment of   plots in Sectors   and   of Rohini\nScheme in Delhi. Between 6th April,  and March   around\norders of allotment came to be issued. Only Woo persons are yet to\nbe issued of the allotment letters. It is settled law that the rate of plot is\nas is prevailing on the date of communication of the allotment letter. B\nBefore the letters of allotment was communicated to the rest of the\nsuceessful applicant, the owners of the lands acquired under the notifica-\ntion issued under Section   had approached the High Court and had\nstay of further proceedings. Consequently, the issuance of the letters of\nallotment was stopped. Subsequently, the stay was vacated on August   C\nand it is stated in the counter-affidavit that the owners had ap\nproached this Court by way of appeal and in September   this Court\nhad dismissed the special leave petitions. In the meanwhile, the Govern\nment of India have pre-determined the cost of the land for allotment of\nQuestion: Can you determine if the High Court's decision to calculate interest on the escalation charges equitably was justified?"

print("Assistant: ", end="", flush=True)

response = generate(
    model,
    tokenizer,
    prompt=prompt,
    max_tokens=200,
    verbose=True 
)

print(response)
