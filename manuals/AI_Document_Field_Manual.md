# Document Field Manual
> Semantic macros for constructing complete, inspectable documents whose genre, argument, section logic, register, provenance, and handoff obligations are explicit.

## Class: Document Genres
> Tokens naming complete document types that carry their own structure, reviewer model, and submission standard

### Subclass: Scientific and Technical Papers
> IMRaD variants, preprints, review articles, conference papers, technical notes

#### Token: [imrad-research-article]
##### taxon
Document Genres → Scientific and Technical Papers → Empirical research article

##### aliases
Original research article, empirical paper, primary research paper

##### use_when
Use this when you need to report a completed empirical study so another researcher can evaluate the question, reproduce the method, inspect the results, and judge the interpretation. You need a disciplined progression from problem and method to evidence and implications rather than a topic essay.

##### implicit_checklist
- State the research question, hypothesis, or objective.
- Describe methods with enough detail for replication or audit.
- Separate observed results from interpretation.
- Connect discussion claims to reported evidence.
- Disclose limitations, uncertainty, and relevant conflicts.
- Supply citations, data availability, and supplementary material as required.

##### description_cues
- “Write this study up for a journal.”
- “Turn these experiments into a paper.”
- “Report what we tested, what happened, and what it means.”
- “Make the work reproducible for other researchers.”

##### boundary
Not [technical-note]; an IMRaD article presents a complete empirical investigation rather than one narrow observation, method adjustment, or implementation detail.

##### checklist_strength
A — Defined by the target journal, publisher instructions, reporting guideline, and disciplinary conventions.

#### Token: [conference-paper]
##### taxon
Document Genres → Scientific and Technical Papers → Conference submission paper

##### aliases
Proceedings paper, symposium paper, workshop paper

##### use_when
Use this when you need to present research within a conference’s strict page, format, anonymity, and review constraints. You need the contribution, evidence, and novelty compressed for rapid expert evaluation.

##### implicit_checklist
- Match the venue template, page limit, and anonymity rules.
- State the contribution early and distinguish it from prior work.
- Present enough method and evidence to support acceptance.
- Allocate limited space according to reviewer decision criteria.
- Include required artifacts, appendices, declarations, and supplementary files.
- Prepare camera-ready metadata after acceptance.

##### description_cues
- “Fit this research into the conference format.”
- “Prepare this for peer review at the annual meeting.”
- “Condense the work without losing the contribution.”
- “Make reviewers see the novelty quickly.”

##### boundary
Not [imrad-research-article]; a conference paper is governed by venue-specific compression, review timing, and proceedings requirements rather than full journal-length exposition.

##### checklist_strength
A — Defined by the named conference, proceedings publisher, track, and submission year.

#### Token: [preprint]
##### taxon
Document Genres → Scientific and Technical Papers → Public manuscript preceding formal publication

##### aliases
Working paper, author manuscript, e-print

##### use_when
Use this when you need to circulate research publicly before or during formal peer review. You need a self-contained manuscript that clearly states its review status, version, authorship, and relationship to later published versions.

##### implicit_checklist
- Identify the manuscript as unreviewed or not yet formally published.
- Record authors, affiliations, version date, and persistent identifier.
- Present complete methods, evidence, limitations, and references.
- Check journal and funder policies governing prior public posting.
- Mark substantive revisions between versions.
- Link the preprint to the final publication when available.

##### description_cues
- “Post this research before journal review finishes.”
- “Share a public manuscript now.”
- “Create a citable early version.”
- “Let others read the full work before publication.”

##### boundary
Not [conference-paper]; a preprint is a publication-status state and public manuscript, not a submission shaped primarily by conference review and proceedings constraints.

##### checklist_strength
A — Defined by the selected preprint repository, publisher policy, funder policy, and disciplinary disclosure rules.

#### Token: [systematic-review-article]
##### taxon
Document Genres → Scientific and Technical Papers → Protocol-driven evidence synthesis

##### aliases
Systematic review, systematic evidence review

##### use_when
Use this when you need to answer a focused question by locating, screening, appraising, and synthesizing all eligible evidence under a declared protocol. You need an auditable search and selection process rather than a selective literature discussion.

##### implicit_checklist
- Define the review question and eligibility criteria.
- Register or declare the review protocol where required.
- Document databases, search strings, dates, and supplemental searches.
- Report screening, exclusions, and reviewer agreement.
- Appraise study quality or risk of bias.
- Synthesize results using justified qualitative or quantitative methods.
- Report limitations, heterogeneity, and certainty of evidence.

##### description_cues
- “Find every eligible study and show how you selected them.”
- “Summarize the total evidence without cherry-picking.”
- “Make the literature search reproducible.”
- “Assess how trustworthy the combined evidence is.”

##### boundary
Not [scoping-review-article]; a systematic review answers a bounded evaluative question and appraises evidence, while a scoping review maps the breadth and structure of a field.

##### checklist_strength
A — Defined by reporting standards such as PRISMA and any named discipline-specific review protocol.

#### Token: [scoping-review-article]
##### taxon
Document Genres → Scientific and Technical Papers → Structured mapping of a literature domain

##### aliases
Scoping review, evidence map, mapping review

##### use_when
Use this when you need to identify what evidence exists, how a field is organized, which concepts and methods recur, and where gaps remain. You need broad coverage and transparent screening without forcing a narrow effect estimate.

##### implicit_checklist
- Define the mapping objective and scope boundaries.
- Declare inclusion and exclusion criteria.
- Document search, screening, and charting procedures.
- Classify studies by concepts, populations, methods, or evidence type.
- Display coverage, clusters, and gaps.
- Distinguish evidence presence from evidence quality or effectiveness.
- Report limitations of the search and categorization scheme.

##### description_cues
- “Map what has been studied in this area.”
- “Show the major themes and missing topics.”
- “Catalog the kinds of evidence that exist.”
- “Give me the shape of the field before narrowing the question.”

##### boundary
Not [systematic-review-article]; a scoping review maps the domain and research landscape rather than resolving one tightly bounded effectiveness or causal question.

##### checklist_strength
A — Defined by standards such as PRISMA-ScR and the named publisher’s review requirements.

#### Token: [technical-note]
##### taxon
Document Genres → Scientific and Technical Papers → Narrow technical contribution report

##### aliases
Research note, brief technical communication, short communication

##### use_when
Use this when you need to publish one bounded method, observation, correction, implementation detail, or preliminary result that does not require a full research article. You need enough context and evidence for the contribution to stand alone without inflating it into a broader study.

##### implicit_checklist
- State the narrow technical contribution.
- Explain why the contribution matters.
- Describe the method or observation precisely.
- Provide the minimum evidence needed for verification.
- Bound claims to the limited scope of the note.
- Identify dependencies, limitations, and applicability.

##### description_cues
- “Publish this one useful technical finding.”
- “Document this method improvement briefly.”
- “Report a narrow result without writing a full paper.”
- “Capture this implementation detail for practitioners.”

##### boundary
Not [methods-paper]; a technical note reports a narrow contribution, while a methods paper establishes and validates a reusable method as its central scholarly product.

##### checklist_strength
B — Institutionally recognized, with structure and length controlled by the target journal or professional society.

#### Token: [methods-paper]
##### taxon
Document Genres → Scientific and Technical Papers → Validated method contribution

##### aliases
Methodology paper, methods article, protocol paper

##### use_when
Use this when the primary contribution is a reusable procedure, instrument, algorithm, assay, workflow, or analytical method. You need to prove how the method works, when it applies, and how its performance compares with alternatives.

##### implicit_checklist
- Define the problem the method addresses.
- Specify inputs, steps, parameters, and required materials.
- Establish validation criteria and benchmarks.
- Compare performance against relevant baselines.
- Report sensitivity, robustness, failure modes, and limits.
- Provide implementation details, code, protocol, or data needed for reuse.
- Separate method validation from later application results.

##### description_cues
- “The method itself is the contribution.”
- “Show others how to reproduce this procedure.”
- “Validate this new measurement or analysis technique.”
- “Compare the new workflow with existing approaches.”

##### boundary
Not [imrad-research-article]; a methods paper centers on the reusable method and its validation rather than a domain finding produced by applying the method.

##### checklist_strength
A — Defined by the target journal, discipline-specific validation standards, and reporting guidelines.

### Subclass: Grant Proposals
> SBIR/STTR, NSF, NIH, ARPA-E, DOE — where internal structure differs by agency

#### Token: [nih-r-series-proposal]
##### taxon
Document Genres → Grant Proposals → NIH investigator-initiated research application

##### aliases
NIH R01 proposal, NIH research project grant application

##### use_when
Use this when you need to request NIH support for a defined biomedical or behavioral research program. You need to align significance, innovation, approach, investigators, environment, human or animal protections, and public-health relevance with NIH review criteria.

##### implicit_checklist
- Complete the required application forms and attachments.
- State specific aims that define the proposed research.
- Establish significance and innovation.
- Present a rigorous, feasible research strategy.
- Address statistical design, biological variables, reproducibility, and authentication.
- Document investigator capability and institutional environment.
- Include budget, biosketches, facilities, data management, and protection plans.
- Map the application to the funding opportunity announcement.

##### description_cues
- “Prepare an NIH research grant.”
- “Write an R01 around these aims.”
- “Make this score well on significance, innovation, and approach.”
- “Build the full biomedical research application.”

##### boundary
Not [nih-sbir-sttr-proposal]; an NIH R-series proposal funds investigator-led research, while an NIH SBIR/STTR proposal also requires commercialization and small-business eligibility architecture.

##### checklist_strength
A — Defined by NIH application guides, the named notice of funding opportunity, and current peer-review criteria.

#### Token: [nih-sbir-sttr-proposal]
##### taxon
Document Genres → Grant Proposals → NIH small-business translational research application

##### aliases
NIH SBIR application, NIH STTR application, NIH small-business proposal

##### use_when
Use this when your small business seeks NIH funding to translate biomedical research toward a commercial product or service. You need a research plan and a credible commercialization path joined into one reviewable application.

##### implicit_checklist
- Establish applicant and project eligibility.
- Define the health problem and technical innovation.
- Present phase-appropriate specific aims and milestones.
- Describe research rigor, feasibility, and risk reduction.
- Explain market need, competition, intellectual property, and regulatory path.
- Identify company, research-institution, and subcontractor roles.
- Supply commercialization history or plan where required.
- Address human subjects, animals, data management, and facilities.

##### description_cues
- “Fund this biomedical startup’s R&D.”
- “Combine the science plan with commercialization.”
- “Prepare an NIH Phase I or Phase II small-business application.”
- “Show both technical feasibility and market potential.”

##### boundary
Not [sbir-phase-i-proposal]; this token is NIH-specific and invokes NIH scientific-review, health-impact, and application requirements in addition to general SBIR phase logic.

##### checklist_strength
A — Defined by NIH SBIR/STTR solicitations, application guides, phase rules, and review criteria.

#### Token: [nsf-research-proposal]
##### taxon
Document Genres → Grant Proposals → NSF research funding application

##### aliases
NSF proposal, NSF standard proposal, NSF collaborative proposal

##### use_when
Use this when you need NSF support for fundamental research, education, infrastructure, or an integrated research program. You need intellectual merit and broader impacts embedded throughout the proposal rather than treated as decorative closing language.

##### implicit_checklist
- Follow the selected program solicitation and PAPPG.
- State the research questions, objectives, and contribution.
- Establish intellectual merit and broader impacts.
- Present a feasible research plan and evaluation approach.
- Address prior NSF support where applicable.
- Include data management, mentoring, facilities, biosketches, and current support.
- Coordinate roles and submissions for collaborative proposals.
- Pass automated compliance checks for format and content.

##### description_cues
- “Submit this research to NSF.”
- “Develop the intellectual merit and broader impacts.”
- “Build a compliant proposal for this NSF program.”
- “Connect the research plan to education or public benefit.”

##### boundary
Not [nih-r-series-proposal]; an NSF proposal follows NSF program architecture and evaluates intellectual merit and broader impacts rather than NIH’s biomedical review framework.

##### checklist_strength
A — Defined by the NSF PAPPG, the named program solicitation, and current NSF review criteria.

#### Token: [doe-research-proposal]
##### taxon
Document Genres → Grant Proposals → Department of Energy research application

##### aliases
DOE proposal, Office of Science application, DOE funding application

##### use_when
Use this when you need Department of Energy support for research connected to an energy, science, security, or infrastructure mission. You need a technically rigorous plan explicitly tied to the funding office’s programmatic objectives and required milestones.

##### implicit_checklist
- Map objectives to the funding opportunity and DOE mission.
- Define the technical basis, research plan, and expected deliverables.
- Establish novelty relative to funded and published work.
- Present milestones, go/no-go criteria, and project schedule.
- Describe facilities, equipment, collaborators, and national-laboratory interfaces.
- Supply budget justification and cost-sharing information where required.
- Address data management, environmental requirements, and export controls.
- Complete all required federal forms and representations.

##### description_cues
- “Apply for DOE research funding.”
- “Tie this work to an energy or national-lab mission.”
- “Build milestones and deliverables for a federal energy program.”
- “Prepare the full application for this DOE opportunity.”

##### boundary
Not [arpa-e-full-application]; a DOE research proposal follows the sponsoring DOE office’s research framework, while ARPA-E applications emphasize transformative energy impact, aggressive milestones, and commercialization.

##### checklist_strength
A — Defined by the named DOE funding opportunity, office guidance, federal forms, and award regulations.

#### Token: [arpa-e-concept-paper]
##### taxon
Document Genres → Grant Proposals → ARPA-E preliminary concept submission

##### aliases
ARPA-E concept paper, concept submission

##### use_when
Use this when you need to secure an invitation to submit a full ARPA-E application. You need to compress the transformative energy concept, technical basis, impact, differentiation, and development path into the agency’s preliminary screening format.

##### implicit_checklist
- State the transformative energy problem and proposed solution.
- Quantify potential impact at relevant scale.
- Distinguish the concept from current technology and funded work.
- Identify the key technical insight and barriers.
- Present credible initial evidence or rationale.
- Define preliminary milestones and team capability.
- Follow topic, page, format, and submission constraints exactly.

##### description_cues
- “Get this idea through ARPA-E’s first screening.”
- “Condense the energy concept before the full application.”
- “Show why this is transformative, not incremental.”
- “Make the agency invite the complete proposal.”

##### boundary
Not [arpa-e-full-application]; a concept paper is a preliminary screening artifact and does not contain the full work plan, budget, management structure, and detailed milestones.

##### checklist_strength
A — Defined by the named ARPA-E funding opportunity and concept-paper instructions.

#### Token: [arpa-e-full-application]
##### taxon
Document Genres → Grant Proposals → ARPA-E invited full funding application

##### aliases
ARPA-E full application, ARPA-E technical volume

##### use_when
Use this after an ARPA-E concept has advanced to full application. You need a complete technical, management, commercialization, impact, milestone, budget, and risk package capable of supporting an award decision.

##### implicit_checklist
- Preserve alignment with the invited concept and funding topic.
- Quantify energy, economic, and emissions impact.
- Describe the technical approach and transformative mechanism.
- Define aggressive milestones, metrics, and go/no-go decisions.
- Present risk-reduction experiments and alternative paths.
- Establish team roles, management cadence, and facilities.
- Develop commercialization and technology-to-market strategy.
- Complete budget, cost share, representations, and required forms.

##### description_cues
- “Turn the invited ARPA-E concept into the full bid.”
- “Add the milestones, budget, and commercialization plan.”
- “Show how the technology reaches meaningful energy scale.”
- “Build an award-ready application.”

##### boundary
Not [doe-research-proposal]; an ARPA-E full application uses ARPA-E’s high-risk, high-impact, milestone-driven technology-development framework rather than a conventional DOE research plan.

##### checklist_strength
A — Defined by the named ARPA-E funding opportunity, full-application instructions, and award terms.

#### Token: [sbir-phase-i-proposal]
##### taxon
Document Genres → Grant Proposals → Small-business feasibility-phase application

##### aliases
SBIR Phase I proposal, STTR Phase I proposal, feasibility-phase small-business bid

##### use_when
Use this when a qualifying small business seeks federal funding to establish technical merit, feasibility, and commercial promise. You need a bounded risk-reduction project rather than a full product-development plan.

##### implicit_checklist
- Confirm agency, applicant, ownership, and principal-investigator eligibility.
- Define the problem, innovation, and commercial relevance.
- Present phase-appropriate technical objectives and work plan.
- Establish measurable feasibility criteria.
- Identify technical risks and mitigation experiments.
- Describe team, facilities, subcontractors, and research partners.
- Outline market, competition, intellectual property, and next-phase path.
- Match agency-specific forms, budget, and topic requirements.

##### description_cues
- “Fund the first feasibility study for this startup technology.”
- “Prove the idea works before full development.”
- “Prepare a federal small-business Phase I application.”
- “Connect technical risk reduction to a commercial opportunity.”

##### boundary
Not [sbir-phase-ii-proposal]; Phase I establishes feasibility, while Phase II expands validated work into substantial development, validation, and commercialization preparation.

##### checklist_strength
A — Defined by the issuing agency’s SBIR/STTR solicitation, topic, eligibility rules, and phase instructions.

#### Token: [sbir-phase-ii-proposal]
##### taxon
Document Genres → Grant Proposals → Small-business development-phase application

##### aliases
SBIR Phase II proposal, STTR Phase II proposal, development-phase small-business bid

##### use_when
Use this when Phase I evidence supports a larger federal investment in development, validation, scale-up, and commercialization. You need to connect prior results to a detailed execution plan and credible market transition.

##### implicit_checklist
- Summarize Phase I results against original feasibility criteria.
- Define Phase II technical objectives, milestones, and deliverables.
- Present development, validation, manufacturing, or scale-up work.
- Quantify technical and programmatic risks.
- Establish commercialization, customer, regulatory, and financing strategy.
- Describe intellectual-property position and competitive advantage.
- Provide management plan, staffing, facilities, and partner commitments.
- Align budget and schedule with agency-specific Phase II requirements.

##### description_cues
- “Build the next-stage proposal from successful Phase I results.”
- “Move from feasibility into product development.”
- “Show how the company reaches customers after the research.”
- “Request the larger follow-on award.”

##### boundary
Not [sbir-phase-i-proposal]; Phase II requires demonstrated feasibility, a broader development program, and a more mature commercialization pathway.

##### checklist_strength
A — Defined by the issuing agency’s Phase II solicitation, prior-award requirements, and commercialization criteria.

### Subclass: Patent Documents
> Provisional, utility, continuation, PCT — claims vs. specification architecture

#### Token: [provisional-patent-application]
##### taxon
Document Genres → Patent Documents → Priority-establishing provisional disclosure

##### aliases
Provisional application, provisional patent filing

##### use_when
Use this when you need to establish an early filing date before a nonprovisional application is ready. You need a technically enabling disclosure broad enough to support later claims, not an informal idea summary.

##### implicit_checklist
- Identify inventors and applicant information.
- Describe the invention in enabling technical detail.
- Include alternatives, variants, ranges, and embodiments.
- Provide figures needed to understand the invention.
- Support terminology likely to appear in later claims.
- Record filing date, fees, cover sheet, and correspondence data.
- Avoid relying on unsupported subject matter in the later application.

##### description_cues
- “File something now to preserve the date.”
- “Capture the invention before public disclosure.”
- “Describe enough variants to support later claims.”
- “Create the first patent filing without final claims.”

##### boundary
Not [nonprovisional-utility-application]; a provisional application establishes priority but is not examined and does not itself mature into an issued patent.

##### checklist_strength
A — Defined by applicable patent law and the filing office’s provisional-application requirements.

#### Token: [nonprovisional-utility-application]
##### taxon
Document Genres → Patent Documents → Examined utility patent application

##### aliases
Utility patent application, regular patent application, nonprovisional application

##### use_when
Use this when you seek an examined patent on a process, machine, manufacture, composition, or qualifying improvement. You need claims and a supporting specification designed to survive examination and define enforceable scope.

##### implicit_checklist
- Identify inventorship, ownership, priority, and related applications.
- Draft claims with supported scope and dependency.
- Provide written description, enablement, and best-mode disclosure where applicable.
- Define terms and embodiments consistently.
- Include compliant drawings, abstract, oath or declaration, and information disclosures.
- Distinguish the invention from known prior art.
- Maintain antecedent basis and claim-specification support.
- Complete filing fees, forms, and formal requirements.

##### description_cues
- “File the full patent application.”
- “Turn this invention disclosure into examinable claims.”
- “Seek enforceable protection for the technology.”
- “Build the claims and specification together.”

##### boundary
Not [provisional-patent-application]; a nonprovisional utility application enters substantive examination and requires formal claims and application components.

##### checklist_strength
A — Defined by patent statutes, examination rules, and the receiving patent office.

#### Token: [continuation-application]
##### taxon
Document Genres → Patent Documents → Same-disclosure follow-on application

##### aliases
Continuation, continuation patent application

##### use_when
Use this when you need additional claim scope based on the same disclosure as a pending parent application. You need new claims without introducing new technical matter.

##### implicit_checklist
- Identify the pending parent and continuity relationship.
- Preserve the parent’s disclosure without adding new matter.
- Draft claims directed to distinct supported scope.
- Confirm copendency at filing.
- Reconcile terminology and claim support across the family.
- Submit required declarations, data sheets, fees, and priority statements.
- Track terminal disclaimers or double-patenting issues where relevant.

##### description_cues
- “Pursue another set of claims from the same specification.”
- “Keep the family alive with different claim scope.”
- “File a follow-on without adding new technical content.”
- “Separate another invention angle from the pending case.”

##### boundary
Not [continuation-in-part-application]; a continuation uses the same disclosure as its parent and cannot rely on newly added subject matter.

##### checklist_strength
A — Defined by patent law and the receiving office’s continuity, copendency, and disclosure rules.

#### Token: [continuation-in-part-application]
##### taxon
Document Genres → Patent Documents → Follow-on application adding new matter

##### aliases
CIP application, continuation-in-part

##### use_when
Use this when the original patent family remains relevant but the invention now includes additional technical subject matter. You need to separate what receives the earlier priority date from what receives only the new filing date.

##### implicit_checklist
- Identify the parent application and continuity relationship.
- Mark or track newly added disclosure.
- Support claims with the correct old or new priority basis.
- Describe integrated and alternative embodiments.
- Analyze intervening prior art against newly added matter.
- Reconcile inventorship for old and new contributions.
- Complete formal filing and priority documentation.

##### description_cues
- “Add new technical material to the existing patent family.”
- “Keep the old disclosure but include later improvements.”
- “Clarify which claims get the earlier date.”
- “File a related application that contains new matter.”

##### boundary
Not [continuation-application]; a continuation-in-part adds new matter and creates claim-specific priority consequences.

##### checklist_strength
A — Defined by patent law and the receiving office’s continuation-in-part and priority rules.

#### Token: [divisional-application]
##### taxon
Document Genres → Patent Documents → Restricted-invention follow-on application

##### aliases
Divisional, divisional patent application

##### use_when
Use this when an application contains multiple inventions and one group must be pursued separately, commonly after a restriction requirement. You need claims directed to disclosed but unelected subject matter while preserving the proper priority relationship.

##### implicit_checklist
- Identify the parent and basis for division.
- Preserve the parent disclosure without new matter.
- Draft claims to the non-elected or distinct invention.
- Confirm filing while the parent remains pending.
- Maintain priority and continuity statements.
- Analyze consonance with any restriction requirement.
- Coordinate prosecution across related claim sets.

##### description_cues
- “Split the disclosed inventions into separate applications.”
- “Pursue the claims we did not elect.”
- “Respond to the examiner’s restriction by filing another case.”
- “Preserve priority for a second invention group.”

##### boundary
Not [continuation-application]; a divisional is directed to a distinct disclosed invention separated from the parent, commonly under a restriction framework.

##### checklist_strength
A — Defined by patent law and the receiving office’s divisional, restriction, and continuity rules.

#### Token: [pct-international-application]
##### taxon
Document Genres → Patent Documents → International patent-cooperation filing

##### aliases
PCT application, international patent application

##### use_when
Use this when you need one coordinated filing to preserve options across multiple patent jurisdictions. You need an internationally compliant application and a deliberate plan for search, publication, preliminary examination, and national-phase entry.

##### implicit_checklist
- Identify applicants, inventors, receiving office, and priority claims.
- Prepare claims, description, abstract, and drawings to PCT standards.
- Select filing language and competent authorities.
- Pay international filing, search, and transmission fees.
- Address sequence listings and biological material where applicable.
- Track international search, publication, amendments, and examination options.
- Plan national or regional phase deadlines and jurisdiction strategy.

##### description_cues
- “Preserve patent rights in many countries with one filing.”
- “Start the international patent process.”
- “Delay country-by-country filings while obtaining a search.”
- “Prepare the application for later national phases.”

##### boundary
Not [nonprovisional-utility-application]; a PCT application coordinates international filing and search but does not itself produce a worldwide patent.

##### checklist_strength
A — Defined by the Patent Cooperation Treaty, WIPO rules, and receiving-office requirements.

#### Token: [patent-office-action-response]
##### taxon
Document Genres → Patent Documents → Substantive prosecution response

##### aliases
Office action response, amendment and response, examination response

##### use_when
Use this when a patent examiner has rejected claims, objected to formalities, or requested clarification. You need a claim-by-claim response that preserves useful scope, answers every ground, and creates a defensible prosecution record.

##### implicit_checklist
- Identify every rejection, objection, and requirement.
- Amend claims with clear markup and support.
- Present legal and technical arguments for patentability.
- Distinguish cited references accurately.
- Address written description, enablement, clarity, and formal issues.
- Avoid unnecessary admissions or narrowing characterizations.
- Observe response deadlines, extension rules, and fee requirements.
- Coordinate interviews, declarations, and evidence where useful.

##### description_cues
- “Answer the examiner’s rejections.”
- “Amend the claims without giving away unnecessary scope.”
- “Explain why the cited references do not teach the invention.”
- “Prepare the next patent prosecution filing.”

##### boundary
Not [nonprovisional-utility-application]; an office-action response modifies and argues an existing application rather than initiating examination.

##### checklist_strength
A — Defined by the receiving patent office’s examination rules, response procedures, and cited legal grounds.

### Subclass: Regulatory Submissions
> FDA 510(k), IDE, PMA, IND; FCC Part 5; DoD CDRLs; EPA submissions

#### Token: [fda-510k-submission]
##### taxon
Document Genres → Regulatory Submissions → Premarket notification based on substantial equivalence

##### aliases
510(k), premarket notification, K submission

##### use_when
Use this when you seek FDA clearance for a medical device by showing substantial equivalence to a legally marketed predicate. You need a complete comparison of intended use, technology, performance, risks, labeling, and testing.

##### implicit_checklist
- Identify the submitter, device, classification, and product code.
- Select and justify an appropriate predicate.
- Compare intended use and technological characteristics.
- Explain differences and their safety or effectiveness implications.
- Supply performance, biocompatibility, software, electrical, sterilization, and clinical evidence as applicable.
- Present risk analysis and standards conformity.
- Include proposed labeling and indications for use.
- Follow electronic submission and administrative requirements.

##### description_cues
- “Get FDA clearance by comparing this device to an existing one.”
- “Build the substantial-equivalence case.”
- “Prepare the medical-device premarket notification.”
- “Show that technical differences do not create new safety questions.”

##### boundary
Not [fda-de-novo-request]; a 510(k) depends on a suitable predicate, while De Novo establishes a new low- or moderate-risk classification without one.

##### checklist_strength
A — Defined by FDA regulations, current guidance, eSTAR requirements, and device-specific standards.

#### Token: [fda-de-novo-request]
##### taxon
Document Genres → Regulatory Submissions → Novel device classification request

##### aliases
De Novo submission, De Novo classification request

##### use_when
Use this when a novel low- or moderate-risk medical device lacks a suitable predicate. You need to define the device type, demonstrate reasonable assurance of safety and effectiveness, and propose controls for the new classification.

##### implicit_checklist
- Describe the device, intended use, users, environment, and operation.
- Explain why no legally marketed predicate supports a 510(k).
- Characterize risks and risk-control measures.
- Present analytical, bench, software, animal, and clinical evidence as applicable.
- Propose classification, regulation number, and special controls.
- Include labeling, standards, manufacturing, and quality information.
- Address benefit-risk and uncertainty.
- Complete required electronic and administrative components.

##### description_cues
- “This device is new and has no good predicate.”
- “Ask FDA to create a new device classification.”
- “Show that the novel device is safe enough for Class I or II.”
- “Propose the controls future products should meet.”

##### boundary
Not [fda-510k-submission]; De Novo creates a classification pathway for a novel device rather than proving equivalence to an existing predicate.

##### checklist_strength
A — Defined by FDA statutes, regulations, guidance, and current electronic-submission requirements.

#### Token: [fda-pma-application]
##### taxon
Document Genres → Regulatory Submissions → High-risk device premarket approval application

##### aliases
PMA, premarket approval submission

##### use_when
Use this when a Class III medical device requires FDA premarket approval based on valid scientific evidence. You need a comprehensive demonstration of safety, effectiveness, manufacturing control, labeling, and clinical benefit-risk.

##### implicit_checklist
- Describe the device, components, principles of operation, and intended use.
- Present nonclinical and clinical evidence.
- Document study protocols, statistics, deviations, and adverse events.
- Provide manufacturing methods, facilities, and quality-system information.
- Submit design, software, cybersecurity, sterilization, and biocompatibility evidence as applicable.
- Establish benefit-risk and address uncertainty.
- Include labeling, training, post-approval commitments, and environmental information.
- Maintain consistency across modules and supplements.

##### description_cues
- “Seek approval for a high-risk medical device.”
- “Build the complete clinical and manufacturing evidence package.”
- “Show FDA that the device is safe and effective.”
- “Prepare the full Class III application.”

##### boundary
Not [fda-510k-submission]; a PMA requires independent valid scientific evidence of safety and effectiveness rather than substantial equivalence.

##### checklist_strength
A — Defined by FDA statutes, regulations, device guidance, and PMA submission requirements.

#### Token: [fda-ide-application]
##### taxon
Document Genres → Regulatory Submissions → Investigational device clinical-study authorization

##### aliases
IDE, investigational device exemption application

##### use_when
Use this when you need FDA authorization to study a significant-risk investigational device in humans. You need a protocol, device dossier, risk analysis, monitoring framework, and protection plan that supports ethical clinical investigation.

##### implicit_checklist
- Describe the investigational device and prior investigations.
- Present manufacturing, controls, and device-accountability procedures.
- Define the clinical protocol, endpoints, population, and statistics.
- Assess risks and mitigation measures.
- Provide informed-consent, investigator, monitoring, and reporting plans.
- Include institutional-review-board information.
- Address labeling and prohibition on commercial promotion.
- Report financial interests and required certifications.

##### description_cues
- “Get permission to test this device in people.”
- “Prepare the clinical-study package for an investigational device.”
- “Show how subjects, data, and devices will be controlled.”
- “Build the significant-risk device submission.”

##### boundary
Not [fda-pma-application]; an IDE authorizes investigation, while a PMA seeks commercial marketing approval.

##### checklist_strength
A — Defined by FDA IDE regulations, human-subject protections, guidance, and study-specific requirements.

#### Token: [fda-ind-application]
##### taxon
Document Genres → Regulatory Submissions → Investigational drug clinical-trial application

##### aliases
IND, investigational new drug application

##### use_when
Use this when you need FDA authorization to administer an investigational drug or biologic to humans. You need enough pharmacology, toxicology, manufacturing, and protocol information to support safe initial or continued clinical testing.

##### implicit_checklist
- Describe the investigational product and development rationale.
- Provide chemistry, manufacturing, and controls information.
- Present pharmacology and toxicology evidence.
- Define clinical protocols and investigator qualifications.
- Establish dose rationale, monitoring, stopping rules, and safety reporting.
- Include informed-consent and institutional-review-board information.
- Supply prior human experience and relevant literature.
- Maintain annual reports, amendments, and safety updates.

##### description_cues
- “Get permission to begin a drug trial.”
- “Combine the manufacturing, animal, and clinical plans.”
- “Show FDA that human exposure can proceed safely.”
- “Prepare the investigational drug application.”

##### boundary
Not [fda-ide-application]; an IND governs investigational drugs and biologics, while an IDE governs investigational medical devices.

##### checklist_strength
A — Defined by FDA IND regulations, guidance, and product-specific requirements.

#### Token: [fcc-part-5-experimental-license-application]
##### taxon
Document Genres → Regulatory Submissions → Experimental radio authorization request

##### aliases
Experimental radio license application, FCC experimental authorization

##### use_when
Use this when you need authority to conduct noncommercial radio-frequency experiments outside ordinary equipment authorization or service rules. You need a technically precise operating plan that demonstrates interference control and regulatory purpose.

##### implicit_checklist
- Identify applicant, eligibility, and experimental purpose.
- Specify frequencies, bandwidths, emissions, power, antennas, and locations.
- Describe equipment and operating schedule.
- Analyze potential interference and coordination requirements.
- Present mitigation, shutdown, and contact procedures.
- Identify federal or nonfederal spectrum interactions.
- Request confidentiality or special conditions where justified.
- Complete FCC forms, exhibits, fees, and certifications.

##### description_cues
- “Get permission to test this radio system.”
- “Operate experimental transmitters outside normal service rules.”
- “Show how the trial avoids harmful interference.”
- “Prepare the FCC experimental application.”

##### boundary
Not [system-requirements-specification]; the FCC application seeks legal authority to conduct defined radio operations rather than specifying an internal system design.

##### checklist_strength
A — Defined by FCC Part 5 rules, filing systems, spectrum policy, and coordination requirements.

#### Token: [dod-cdrl-data-item]
##### taxon
Document Genres → Regulatory Submissions → Contractually required defense data deliverable

##### aliases
CDRL submission, contract data item, DD Form 1423 deliverable

##### use_when
Use this when a defense contract requires a named data item under a Contract Data Requirements List. You need the document to satisfy the cited Data Item Description, contract tailoring, delivery schedule, markings, and acceptance criteria.

##### implicit_checklist
- Identify the CDRL number, DID, contract, and delivery event.
- Apply every contract-specific tailoring instruction.
- Use required content, format, distribution, and security markings.
- Trace technical content to contract requirements and configuration baseline.
- Coordinate approvals, signatures, and data-rights legends.
- Verify classification, controlled-information, and export restrictions.
- Package files using required naming and transmission conventions.
- Retain submission and acceptance evidence.

##### description_cues
- “Deliver the required report under this defense contract.”
- “Match the DD Form 1423 and cited data-item description.”
- “Prepare the contractor data package for government acceptance.”
- “Apply the required markings and delivery schedule.”

##### boundary
Not [technical-data-package]; a CDRL data item is a contractually scheduled deliverable, while a technical data package is a particular technical-information set that can itself be required by a CDRL.

##### checklist_strength
A — Defined by the contract, DD Form 1423, cited Data Item Description, security rules, and delivery instructions.

#### Token: [epa-regulatory-submission]
##### taxon
Document Genres → Regulatory Submissions → Environmental authorization or compliance filing

##### aliases
EPA filing, environmental regulatory submission

##### use_when
Use this when you need EPA review, registration, approval, reporting, or compliance action under a named environmental program. You need to organize scientific, operational, exposure, emissions, toxicity, labeling, or facility evidence around the controlling statute and submission pathway.

##### implicit_checklist
- Identify the governing statute, rule, program, and submission type.
- Define the regulated substance, product, activity, facility, or emission source.
- Present required scientific, engineering, monitoring, or exposure data.
- Apply approved methods, models, and quality controls.
- Address risk, environmental fate, mitigation, and alternatives where required.
- Complete certifications, confidential-business-information claims, and recordkeeping.
- Use required electronic forms, identifiers, and data schemas.
- Track agency questions, amendments, and reporting obligations.

##### description_cues
- “Prepare the environmental filing for this product or facility.”
- “Submit the required emissions, toxicity, or exposure evidence.”
- “Get EPA approval under the named program.”
- “Build the compliance package around the controlling rule.”

##### boundary
Not [fda-pma-application]; an EPA submission is governed by environmental statutes and program-specific risk or compliance criteria rather than medical-product safety and effectiveness standards.

##### checklist_strength
A — Defined by the named EPA statute, regulation, program guidance, methods, and electronic filing requirements.

### Subclass: Investor and Feasibility Documents
> Pitch decks, technical due diligence reports, feasibility studies, investor memos

#### Token: [investor-pitch-deck]
##### taxon
Document Genres → Investor and Feasibility Documents → Fundraising presentation

##### aliases
Fundraising deck, venture deck, investor presentation

##### use_when
Use this when you need investors to understand the company, opportunity, evidence, business model, team, and financing request quickly. You need a decision-oriented narrative that creates a credible path from problem to return.

##### implicit_checklist
- State the company thesis and customer problem.
- Demonstrate product, differentiation, and evidence of demand.
- Quantify market and business model.
- Present traction, economics, competition, and defensibility.
- Establish team capability.
- Define financing request, use of funds, milestones, and runway.
- Disclose material risks without obscuring the case.
- Maintain consistency with the financial model and data room.

##### description_cues
- “Explain the company to investors in fifteen minutes.”
- “Build the fundraising story.”
- “Show why this becomes a large, defensible business.”
- “State what capital is needed and what it accomplishes.”

##### boundary
Not [investment-memo]; a pitch deck advocates the company’s case in presentation form, while an investment memo records an investor’s structured underwriting analysis and decision.

##### checklist_strength
C — Practitioner-dependent; name the investor type, financing stage, target decision, and meeting context.

#### Token: [investment-memo]
##### taxon
Document Genres → Investor and Feasibility Documents → Investment underwriting decision record

##### aliases
Investment committee memo, deal memo, underwriting memo

##### use_when
Use this when you need an investment team or committee to decide whether to fund, acquire, or continue diligence on an opportunity. You need a balanced record of thesis, evidence, valuation, risks, alternatives, and recommended action.

##### implicit_checklist
- State the proposed decision and transaction terms.
- Present the investment thesis and value-creation mechanism.
- Analyze market, product, team, traction, economics, and competition.
- Reconcile financial projections with source evidence.
- Identify material risks, mitigations, and disconfirming evidence.
- Compare alternatives and opportunity cost.
- Define conditions, covenants, milestones, and follow-up diligence.
- Record recommendation, dissent, and approval status.

##### description_cues
- “Write the case the investment committee will vote on.”
- “Show both why to invest and why not to.”
- “Turn diligence into a decision record.”
- “State the recommended terms and unresolved risks.”

##### boundary
Not [investor-pitch-deck]; an investment memo is the evaluator’s underwriting artifact rather than the issuer’s fundraising presentation.

##### checklist_strength
B — Institutionally recognized, with structure controlled by the named fund, lender, committee, or corporate-development process.

#### Token: [technical-due-diligence-report]
##### taxon
Document Genres → Investor and Feasibility Documents → Independent technology assessment

##### aliases
Technology diligence report, technical diligence assessment

##### use_when
Use this when a buyer, investor, lender, or partner needs to determine whether a technology performs as represented and can support the contemplated transaction. You need to connect technical evidence to commercial, operational, legal, and integration consequences.

##### implicit_checklist
- Define diligence scope, access limits, and materiality threshold.
- Describe architecture, performance, maturity, and dependencies.
- Verify critical technical claims against evidence.
- Assess scalability, reliability, security, maintainability, and technical debt.
- Examine team capability, development process, and key-person risk.
- Identify intellectual-property, licensing, data, and supplier dependencies.
- Quantify remediation, integration, and capital requirements.
- Separate verified facts, assumptions, findings, and open questions.

##### description_cues
- “Tell us whether the technology is real.”
- “Check whether the system can scale after acquisition.”
- “Verify the founders’ technical claims.”
- “Translate engineering weaknesses into deal consequences.”

##### boundary
Not [engineering-assessment]; technical due diligence is transaction-driven and evaluates material risk for a buyer or investor rather than solely judging engineering adequacy.

##### checklist_strength
C — Practitioner-dependent; name the transaction, recipient, materiality threshold, and decision deadline.

#### Token: [commercial-due-diligence-report]
##### taxon
Document Genres → Investor and Feasibility Documents → Market and business viability assessment

##### aliases
Commercial diligence report, market diligence report

##### use_when
Use this when a decision-maker needs independent evidence about market size, demand, competition, pricing, customers, and growth assumptions. You need to test the commercial story against external and primary evidence.

##### implicit_checklist
- Define the market, segment, geography, and time horizon.
- Validate customer problem, willingness to pay, and buying process.
- Size the opportunity using transparent methods and scenarios.
- Assess competitors, substitutes, and barriers.
- Test pricing, retention, unit economics, and sales assumptions.
- Reconcile management claims with customer and market evidence.
- Identify growth constraints, concentration, and regulatory exposure.
- State implications for valuation and investment thesis.

##### description_cues
- “Check whether the market story is true.”
- “Validate customer demand and pricing.”
- “Test the growth assumptions before investing.”
- “Show what the company must win against.”

##### boundary
Not [technical-due-diligence-report]; commercial diligence evaluates market and business viability rather than the truth and scalability of the underlying technology.

##### checklist_strength
C — Practitioner-dependent; name the transaction, market definition, investor, and decision criteria.

#### Token: [feasibility-study]
##### taxon
Document Genres → Investor and Feasibility Documents → Viability determination before commitment

##### aliases
Feasibility assessment, viability study, pre-feasibility study

##### use_when
Use this when you need to decide whether a proposed project, product, facility, program, or technology can be executed under real constraints. You need a traceable judgment across technical, economic, operational, legal, schedule, and resource dimensions.

##### implicit_checklist
- Define the proposed outcome and decision threshold.
- State assumptions, constraints, dependencies, and alternatives.
- Assess technical feasibility and maturity.
- Evaluate cost, schedule, staffing, infrastructure, and supply chain.
- Analyze market, regulatory, environmental, and operational conditions.
- Identify risks, sensitivities, and fatal flaws.
- Compare viable options.
- State a go, conditional-go, defer, or no-go conclusion.

##### description_cues
- “Can this actually be done?”
- “Decide whether the project is worth pursuing.”
- “Identify fatal flaws before committing capital.”
- “Compare the practical paths to execution.”

##### boundary
Not [trade-study-report]; a feasibility study determines whether the overall undertaking is viable, while a trade study selects among technically feasible alternatives.

##### checklist_strength
B — Institutionally recognized, with thresholds controlled by the named sponsor, investor, operator, or approval body.

#### Token: [data-room-index]
##### taxon
Document Genres → Investor and Feasibility Documents → Diligence evidence inventory

##### aliases
Virtual data room index, diligence request index, disclosure index

##### use_when
Use this when reviewers need a navigable inventory of documents supporting a transaction, financing, audit, or partnership. You need to expose what exists, where it is, which request it answers, and what remains missing.

##### implicit_checklist
- Organize materials by diligence workstream and request.
- Assign stable identifiers, titles, dates, owners, and versions.
- Link each item to its storage location.
- Mark confidentiality, privilege, personal data, and access restrictions.
- Identify superseded, duplicate, missing, and pending materials.
- Track reviewer questions and supplemental uploads.
- Preserve an exportable snapshot of the disclosed set.
- Reconcile the index with actual folder contents.

##### description_cues
- “Show reviewers everything in the deal room.”
- “Map each diligence request to the supporting file.”
- “Identify which requested documents are missing.”
- “Create a reliable inventory of what was disclosed.”

##### boundary
Not [document-set-manifest]; a data-room index is organized for external diligence and access control, while a document-set manifest governs internal assembly and identity of a deliverable set.

##### checklist_strength
B — Institutionally recognized, with structure controlled by the transaction process, diligence request list, and disclosure protocol.

### Subclass: Technical Reports
> Due diligence reports, engineering assessments, failure analyses, design reviews, CONOPs, red-team reports

#### Token: [engineering-assessment]
##### taxon
Document Genres → Technical Reports → Evidence-based engineering condition judgment

##### aliases
Technical assessment, engineering evaluation, engineering study

##### use_when
Use this when you need an authoritative judgment about a system, design, facility, component, or technical proposal. You need findings tied to criteria, evidence, consequences, and recommended actions.

##### implicit_checklist
- Define scope, subject, criteria, and limitations.
- Describe the system and operating context.
- Review calculations, tests, records, observations, and assumptions.
- Compare actual or proposed performance with requirements.
- Classify findings by severity and consequence.
- Identify uncertainty, data gaps, and dependencies.
- Recommend corrective actions or decision paths.
- Preserve reviewer qualifications and evidence traceability.

##### description_cues
- “Have an engineer judge whether this is adequate.”
- “Assess the technical condition against requirements.”
- “Identify deficiencies and what they mean.”
- “Turn inspections and calculations into a decision.”

##### boundary
Not [failure-analysis-report]; an engineering assessment judges overall adequacy or condition, while a failure analysis explains a specific adverse event or failure mechanism.

##### checklist_strength
B — Institutionally recognized, with criteria determined by the named engineering discipline, owner, regulator, or review authority.

#### Token: [failure-analysis-report]
##### taxon
Document Genres → Technical Reports → Failure mechanism investigation

##### aliases
Failure investigation report, forensic engineering report

##### use_when
Use this when a component, system, process, or product has failed and you need to determine how and why. You need a disciplined chain from evidence preservation through mechanism, contributing factors, and corrective action.

##### implicit_checklist
- Define the failure event, timeline, and affected configuration.
- Preserve evidence and chain of custody.
- Document inspection, testing, imaging, and analytical methods.
- Distinguish failure mode, mechanism, cause, and contributing conditions.
- Evaluate competing hypotheses.
- Connect conclusions to physical or recorded evidence.
- Identify recurrence risk and corrective actions.
- Record uncertainty and unresolved questions.

##### description_cues
- “Find out why this part broke.”
- “Explain the physical mechanism behind the failure.”
- “Rule out competing causes.”
- “Recommend how to prevent recurrence.”

##### boundary
Not [root-cause-analysis-report]; failure analysis centers on the technical failure mechanism, while root-cause analysis can address broader organizational, process, or systemic causes.

##### checklist_strength
B — Institutionally recognized, with methods governed by the relevant engineering discipline, laboratory, insurer, regulator, or court.

#### Token: [design-review-package]
##### taxon
Document Genres → Technical Reports → Formal design-maturity decision package

##### aliases
Design review report, PDR package, CDR package, design review data package

##### use_when
Use this when a technical authority must decide whether a design is mature enough to proceed to the next lifecycle stage. You need coordinated evidence across requirements, architecture, analyses, interfaces, risks, verification, manufacturing, and unresolved actions.

##### implicit_checklist
- Identify review type, entry criteria, and decision authority.
- Establish configuration baseline and design maturity.
- Trace requirements to design and verification methods.
- Present architecture, interfaces, analyses, and key trades.
- Review safety, reliability, security, manufacturing, and supportability.
- Identify risks, waivers, deviations, and open actions.
- Record review findings, dispositions, owners, and due dates.
- State pass, conditional pass, recycle, or fail decision.

##### description_cues
- “Prepare the design for PDR or CDR.”
- “Show that the system is ready for the next phase.”
- “Collect the evidence the review board must inspect.”
- “Record every open action and disposition.”

##### boundary
Not [engineering-assessment]; a design-review package supports a formal lifecycle gate with defined entry and exit criteria rather than a general technical judgment.

##### checklist_strength
A — Defined by the named lifecycle standard, contract, agency handbook, or organizational review procedure.

#### Token: [concept-of-operations]
##### taxon
Document Genres → Technical Reports → Operational concept description

##### aliases
CONOPS, operational concept document

##### use_when
Use this when stakeholders need a shared picture of how a future or changed system will operate in real missions, environments, and scenarios. You need to describe actors, workflows, states, information exchanges, constraints, and operational outcomes without prematurely replacing them with detailed design.

##### implicit_checklist
- Define mission, objectives, scope, and stakeholders.
- Describe current and proposed operational contexts.
- Identify actors, roles, responsibilities, and external systems.
- Present normal, degraded, contingency, and emergency scenarios.
- Describe information, material, and control flows.
- State assumptions, constraints, interfaces, and operational measures.
- Identify transition, training, sustainment, and support implications.
- Trace scenarios to capability needs.

##### description_cues
- “Show how people will actually use and operate the future system.”
- “Describe the mission before designing the internals.”
- “Walk through normal and emergency scenarios.”
- “Align operators, engineers, and decision-makers on the concept.”

##### boundary
Not [system-requirements-specification]; a CONOPS describes operational use and mission context, while a requirements specification states testable obligations the system must satisfy.

##### checklist_strength
A — Defined when a named standard, acquisition framework, or agency CONOPS template governs the document; otherwise B.

#### Token: [red-team-report]
##### taxon
Document Genres → Technical Reports → Adversarial assessment report

##### aliases
Adversarial review report, penetration assessment report, challenge report

##### use_when
Use this when an independent team has intentionally tried to defeat, exploit, disprove, or stress a system, plan, claim, or organization. You need findings that separate tested attack paths from conjecture and connect weaknesses to consequences and remediation.

##### implicit_checklist
- Define authorization, scope, rules of engagement, and protected boundaries.
- Describe adversary model, methods, tools, and test conditions.
- Record evidence for each attempted and successful path.
- Distinguish exploitable findings from theoretical concerns.
- Rate severity using declared criteria.
- Describe detection, response, and recovery performance.
- Recommend prioritized remediation and retest conditions.
- Protect sensitive exploit details and operational data.

##### description_cues
- “Try to break the system and report what worked.”
- “Challenge the plan from an adversary’s perspective.”
- “Show the attack paths, evidence, and consequences.”
- “Prioritize what must be fixed before deployment.”

##### boundary
Not [technical-due-diligence-report]; a red-team report is generated through adversarial testing, while technical diligence evaluates broader transaction risk and technical credibility.

##### checklist_strength
B — Institutionally recognized, with methods and disclosure controlled by the named security, defense, safety, or review program.

#### Token: [root-cause-analysis-report]
##### taxon
Document Genres → Technical Reports → Systemic cause and corrective-action investigation

##### aliases
RCA report, causal investigation report, corrective-action report

##### use_when
Use this when an incident, defect, deviation, or recurring problem requires explanation beyond the immediate failure. You need to identify causal factors that, when corrected, reduce recurrence rather than merely repairing the visible symptom.

##### implicit_checklist
- Define the event, impact, timeline, and detection path.
- Separate immediate causes, contributing factors, and root causes.
- Collect records, interviews, measurements, and configuration evidence.
- Test causal hypotheses against counterfactuals and recurrence patterns.
- Identify process, design, training, management, and control failures.
- Define corrective and preventive actions.
- Assign owners, deadlines, effectiveness checks, and closure evidence.
- Distinguish evidence from inference.

##### description_cues
- “Explain why this kept happening.”
- “Go beyond the broken part to the system causes.”
- “Identify actions that prevent recurrence.”
- “Test whether the proposed cause actually explains the event.”

##### boundary
Not [failure-analysis-report]; root-cause analysis addresses the broader causal system and corrective controls rather than only the physical or technical failure mechanism.

##### checklist_strength
B — Institutionally recognized, with methods controlled by the named quality, safety, reliability, or incident-management system.

#### Token: [trade-study-report]
##### taxon
Document Genres → Technical Reports → Structured alternative-selection analysis

##### aliases
Alternatives analysis, option trade study, decision analysis report

##### use_when
Use this when several feasible technical options compete and a decision-maker needs a defensible selection. You need explicit criteria, weights, evidence, sensitivities, and tradeoffs rather than an unexplained preference.

##### implicit_checklist
- Define the decision and viable alternatives.
- Establish screening and selection criteria.
- Declare weights, thresholds, assumptions, and constraints.
- Gather comparable evidence for each option.
- Score or analyze alternatives consistently.
- Test sensitivity to uncertain inputs and weight changes.
- Record risks, dependencies, and nonquantifiable factors.
- State the recommended option and rejected alternatives.

##### description_cues
- “Compare the feasible options and choose one.”
- “Show why this design wins under stated criteria.”
- “Test whether the decision changes when assumptions move.”
- “Create a defensible record of the trade.”

##### boundary
Not [feasibility-study]; a trade study selects among viable alternatives, while a feasibility study determines whether the undertaking itself can succeed.

##### checklist_strength
B — Institutionally recognized, with criteria and decision authority defined by the named program, review board, or acquisition process.

#### Token: [verification-report]
##### taxon
Document Genres → Technical Reports → Requirement-verification evidence report

##### aliases
Test and verification report, qualification report, compliance verification report

##### use_when
Use this when you need to prove that a system, component, process, or product satisfies specified requirements. You need a requirement-by-requirement record of method, configuration, results, deviations, and disposition.

##### implicit_checklist
- Identify the verified item and configuration baseline.
- Trace each requirement to a verification method.
- Reference approved procedures and acceptance criteria.
- Record equipment, environment, data, and execution conditions.
- Report results without hiding failures or anomalies.
- Document deviations, waivers, retests, and corrective actions.
- State pass, fail, partial, or not-verified status for each requirement.
- Preserve reviewer approval and evidence locations.

##### description_cues
- “Prove that the system meets every requirement.”
- “Turn the completed tests into an acceptance record.”
- “Show which requirements passed and which remain open.”
- “Document the exact configuration that was verified.”

##### boundary
Not [test-plan]; a verification report records executed evidence and dispositions, while a test plan defines future testing and acceptance methods.

##### checklist_strength
A — Defined by the governing specification, verification plan, contract, standard, and approval authority.

### Subclass: Reference and Procedural Documents
> ICDs, TDPs, V&V plans, IFUs, SOPs, specifications, test plans

#### Token: [interface-control-document]
##### taxon
Document Genres → Reference and Procedural Documents → Controlled interface definition

##### aliases
ICD, interface specification, interface agreement

##### use_when
Use this when two or more systems, components, teams, or organizations must interact without ambiguity. You need one controlled reference for physical, electrical, software, data, timing, protocol, and responsibility boundaries.

##### implicit_checklist
- Identify interfacing entities, owners, and configuration versions.
- Define physical, electrical, logical, data, timing, and environmental characteristics.
- Specify units, tolerances, protocols, schemas, and error behavior.
- Assign responsibilities on each side of the boundary.
- Describe initialization, normal operation, degradation, and shutdown.
- Trace interface requirements to verification.
- Control changes, approvals, and compatibility impacts.
- Resolve conflicts with higher-level specifications.

##### description_cues
- “Define exactly how these two systems connect.”
- “Stop both teams from making different interface assumptions.”
- “Specify messages, pins, timing, and responsibilities.”
- “Create one controlled boundary contract.”

##### boundary
Not [system-requirements-specification]; an ICD governs interactions across a boundary, while a system requirements specification governs the obligations of the system as a whole.

##### checklist_strength
A — Defined by the named interface standard, contract, configuration-management process, and participating authorities.

#### Token: [technical-data-package]
##### taxon
Document Genres → Reference and Procedural Documents → Product-definition data set

##### aliases
TDP, product definition package, manufacturing data package

##### use_when
Use this when another organization must manufacture, inspect, procure, support, or reproduce an item without hidden creator knowledge. You need a controlled, complete set of drawings, models, specifications, lists, software, and quality information.

##### implicit_checklist
- Define the item, configuration, and package level.
- Include drawings, models, bills of material, specifications, and process data.
- Identify materials, tolerances, finishes, and special processes.
- Supply inspection, acceptance, and quality requirements.
- Include software, firmware, source, or build information where applicable.
- Apply data-rights, security, export, and proprietary markings.
- Control revisions, change notices, and effectivity.
- Validate package completeness against intended use.

##### description_cues
- “Give another manufacturer everything needed to build the item.”
- “Package the complete product definition.”
- “Remove dependence on tribal knowledge.”
- “Deliver the drawings, parts, processes, and acceptance data together.”

##### boundary
Not [document-set-manifest]; a technical data package contains the authoritative product-definition content, while a manifest only inventories a document set.

##### checklist_strength
A — Defined by the contract, acquisition standard, data-item description, and required TDP level.

#### Token: [verification-validation-plan]
##### taxon
Document Genres → Reference and Procedural Documents → Verification and validation strategy

##### aliases
V&V plan, verification plan, validation master plan

##### use_when
Use this when you need to define how requirements will be proven and how the resulting system will be shown fit for intended use. You need methods, responsibilities, environments, evidence, sequencing, and acceptance logic before execution begins.

##### implicit_checklist
- Define verification and validation scope.
- Identify requirements, user needs, risks, and intended use.
- Assign analysis, inspection, demonstration, and test methods.
- Define environments, configurations, tools, and independence.
- Establish acceptance criteria and evidence records.
- Sequence activities around dependencies and maturity.
- Address anomalies, deviations, regression, and revalidation.
- Define approvals, traceability, reporting, and closure.

##### description_cues
- “Plan how every requirement will be proven.”
- “Separate technical verification from user validation.”
- “Define the evidence needed before release.”
- “Coordinate tests, analyses, inspections, and approvals.”

##### boundary
Not [test-plan]; a V&V plan governs the complete verification and validation strategy, while a test plan governs one test campaign or test scope.

##### checklist_strength
A — Defined by the governing lifecycle, quality, regulatory, or engineering standard.

#### Token: [instructions-for-use]
##### taxon
Document Genres → Reference and Procedural Documents → Regulated user-operation instructions

##### aliases
IFU, directions for use, user instructions

##### use_when
Use this when users must operate a product safely and effectively under defined conditions. You need instructions that connect intended purpose, setup, operation, warnings, maintenance, disposal, and troubleshooting to the actual user population and risk controls.

##### implicit_checklist
- State intended purpose, users, population, and environment.
- Identify contraindications, warnings, precautions, and residual risks.
- Describe contents, setup, installation, and pre-use checks.
- Present ordered operating steps with decision points.
- Explain cleaning, maintenance, storage, transport, and disposal.
- Provide troubleshooting and emergency actions.
- Use validated terminology, symbols, translations, and readability.
- Maintain consistency with labeling, risk analysis, and product configuration.

##### description_cues
- “Tell the end user how to operate this safely.”
- “Convert risk controls into usable instructions.”
- “Cover setup, normal use, cleaning, and troubleshooting.”
- “Prepare the regulated user directions.”

##### boundary
Not [maintenance-manual]; an IFU addresses safe intended use by the defined user, while a maintenance manual supports technical servicing and restoration.

##### checklist_strength
A — Defined by the applicable product regulations, labeling standards, risk-management file, and market jurisdiction.

#### Token: [standard-operating-procedure]
##### taxon
Document Genres → Reference and Procedural Documents → Controlled repeatable work procedure

##### aliases
SOP, controlled procedure, work procedure

##### use_when
Use this when a recurring activity must be performed consistently, safely, and audibly across people or sites. You need responsibilities, prerequisites, ordered steps, records, exceptions, and controls rather than informal instructions.

##### implicit_checklist
- Define purpose, scope, applicability, and ownership.
- Identify qualifications, prerequisites, tools, and materials.
- Present ordered actions and decision points.
- State safety, quality, data-integrity, and contamination controls.
- Define required records and acceptance checks.
- Address deviations, exceptions, escalation, and emergency handling.
- Link related forms, systems, and procedures.
- Control approval, training, revision, and effective date.

##### description_cues
- “Make everyone perform this process the same way.”
- “Turn tribal knowledge into a controlled procedure.”
- “Specify who does what and what records they create.”
- “Make deviations visible and reviewable.”

##### boundary
Not [instructions-for-use]; an SOP governs organizational work under controlled roles, while an IFU instructs the product’s intended user.

##### checklist_strength
A — Defined when governed by a named quality or regulatory system; otherwise B under the organization’s document-control procedure.

#### Token: [system-requirements-specification]
##### taxon
Document Genres → Reference and Procedural Documents → Controlled system obligation baseline

##### aliases
SRS, system specification, requirements specification

##### use_when
Use this when you need one authoritative statement of what a system must do, how well it must perform, and which constraints it must obey. You need atomic, testable, traceable requirements rather than design preferences or narrative aspirations.

##### implicit_checklist
- Define system scope, boundary, users, and operating context.
- State functional, performance, interface, safety, security, and quality requirements.
- Use unique identifiers and controlled normative language.
- Make each requirement necessary, feasible, unambiguous, and verifiable.
- Record rationale, source, priority, and allocation.
- Resolve conflicts, assumptions, and dependencies.
- Trace requirements to higher-level needs and verification methods.
- Control baseline, changes, waivers, and approvals.

##### description_cues
- “State exactly what the system is obligated to do.”
- “Turn stakeholder needs into testable requirements.”
- “Create the baseline designers and testers will use.”
- “Remove ambiguous words and hidden assumptions.”

##### boundary
Not [concept-of-operations]; a requirements specification states binding, verifiable obligations, while a CONOPS describes operational use and stakeholder context.

##### checklist_strength
A — Defined by the named requirements standard, contract, regulatory framework, and configuration-control process.

#### Token: [test-plan]
##### taxon
Document Genres → Reference and Procedural Documents → Planned test campaign definition

##### aliases
Test protocol, qualification test plan, validation test plan

##### use_when
Use this when you need approval for how a product, system, hypothesis, or requirement will be tested before execution. You need controlled objectives, configurations, methods, data, acceptance criteria, and responsibilities.

##### implicit_checklist
- Define test objectives, scope, and requirements covered.
- Identify test articles, configurations, environments, and equipment.
- Specify procedures, sequence, inputs, and repetitions.
- Establish acceptance criteria before execution.
- Define instrumentation, calibration, data capture, and analysis.
- Address safety, hazards, anomalies, aborts, and contingencies.
- Assign roles, witnesses, approvals, and schedule.
- Define reporting, retention, and retest rules.

##### description_cues
- “Write down exactly how we will test this.”
- “Agree on pass and fail criteria before running anything.”
- “Specify equipment, setup, sequence, and data.”
- “Prepare the test for approval and witnessing.”

##### boundary
Not [verification-report]; a test plan defines intended execution and criteria, while a verification report records what was executed and what passed.

##### checklist_strength
A — Defined by the governing requirement, standard, quality system, contract, and test authority.

#### Token: [maintenance-manual]
##### taxon
Document Genres → Reference and Procedural Documents → Technical sustainment instructions

##### aliases
Service manual, repair manual, maintenance instructions

##### use_when
Use this when technicians must inspect, maintain, diagnose, repair, and return an asset to service. You need configuration-aware procedures, safety controls, tolerances, parts, tools, records, and release criteria.

##### implicit_checklist
- Identify covered models, configurations, and skill levels.
- Define preventive and corrective maintenance intervals.
- State hazards, isolation, lockout, and protective measures.
- Provide inspection, diagnostic, disassembly, repair, and reassembly steps.
- Specify tools, parts, consumables, torques, tolerances, and settings.
- Define functional checks and return-to-service criteria.
- Include troubleshooting logic and fault isolation.
- Control revisions, service bulletins, and maintenance records.

##### description_cues
- “Help a technician keep this equipment operational.”
- “Document inspection, repair, and return-to-service steps.”
- “Specify parts, tools, tolerances, and safety isolation.”
- “Build the service reference for the asset.”

##### boundary
Not [instructions-for-use]; a maintenance manual supports trained service personnel and restoration activities rather than ordinary intended operation.

##### checklist_strength
A — Defined by applicable safety, aviation, medical, industrial, military, or manufacturer service standards.

### Subclass: Legal and Contractual Documents
> SOWs, MOUs, NDAs, licensing agreements, invention disclosures

#### Token: [statement-of-work]
##### taxon
Document Genres → Legal and Contractual Documents → Contract performance definition

##### aliases
SOW, scope of work, performance work statement

##### use_when
Use this when two parties need a binding description of work, deliverables, responsibilities, schedule, acceptance, and change control. You need to convert broad commercial intent into inspectable performance obligations.

##### implicit_checklist
- Define purpose, scope, exclusions, and assumptions.
- Identify tasks, work packages, and responsibilities.
- Specify deliverables, formats, due dates, and acceptance criteria.
- Establish dependencies, customer-furnished inputs, and access.
- Define milestones, reporting, governance, and escalation.
- Address pricing basis, invoicing triggers, and expenses where applicable.
- Establish change-control and out-of-scope procedures.
- Align terms with the governing agreement.

##### description_cues
- “Spell out exactly what the vendor will do.”
- “Define the deliverables and how they will be accepted.”
- “Prevent scope disputes.”
- “Tie work, dates, responsibilities, and payment together.”

##### boundary
Not [memorandum-of-understanding]; a statement of work defines executable performance obligations, while an MOU records broader cooperation or intent.

##### checklist_strength
B — Institutionally recognized, with enforceability and structure controlled by the governing contract, jurisdiction, and procurement regime.

#### Token: [memorandum-of-understanding]
##### taxon
Document Genres → Legal and Contractual Documents → Cooperative intent and responsibility framework

##### aliases
MOU, memorandum of agreement, letter of understanding

##### use_when
Use this when parties need to record shared objectives, roles, coordination, and anticipated commitments before or outside a detailed contract. You need to make clear which provisions are binding and which express intent only.

##### implicit_checklist
- Identify parties, purpose, and shared objectives.
- Define roles, contributions, governance, and communication.
- State term, review, amendment, and termination.
- Address confidentiality, data, intellectual property, publicity, and costs.
- Distinguish binding from nonbinding provisions.
- Identify follow-on agreements or approvals required.
- Specify dispute and escalation paths.
- Obtain authorized signatures.

##### description_cues
- “Record how the organizations plan to work together.”
- “Clarify responsibilities before the full contract.”
- “Separate shared intent from binding commitments.”
- “Create a signed cooperation framework.”

##### boundary
Not [statement-of-work]; an MOU establishes a cooperation framework, while a statement of work defines specific deliverables and performance acceptance.

##### checklist_strength
B — Institutionally recognized, with legal effect controlled by wording, jurisdiction, parties, and named purpose.

#### Token: [nondisclosure-agreement]
##### taxon
Document Genres → Legal and Contractual Documents → Confidential-information protection agreement

##### aliases
NDA, confidentiality agreement, confidential disclosure agreement

##### use_when
Use this when parties will exchange nonpublic information and need enforceable rules governing use, access, protection, and disclosure. You need the confidentiality boundary to match the real transaction and information flow.

##### implicit_checklist
- Identify parties and permitted disclosure direction.
- Define confidential information and exclusions.
- State permitted purpose and use restrictions.
- Limit access to authorized recipients.
- Establish protection standard and security obligations.
- Address compelled disclosure, notice, and cooperation.
- Define term, survival, return, destruction, and residuals.
- Address remedies, governing law, and no-license language.

##### description_cues
- “Protect information shared during these discussions.”
- “Limit the other party to using the data for one purpose.”
- “Define what is confidential and what is not.”
- “Require return or destruction when talks end.”

##### boundary
Not [data-use-agreement]; an NDA broadly protects confidential information, while a data-use agreement governs permitted processing and handling of a defined data set.

##### checklist_strength
B — Institutionally recognized, with enforceability controlled by jurisdiction, transaction, information category, and recipient.

#### Token: [license-agreement]
##### taxon
Document Genres → Legal and Contractual Documents → Intellectual-property permission and commercialization agreement

##### aliases
IP license, software license agreement, patent license agreement

##### use_when
Use this when an owner grants another party defined rights to use, make, sell, distribute, modify, sublicense, or commercialize intellectual property. You need scope, economics, control, enforcement, and termination aligned with the actual asset and business model.

##### implicit_checklist
- Identify licensed intellectual property and ownership.
- Define field, territory, exclusivity, duration, and permitted activities.
- Address sublicensing, affiliates, contractors, and assignment.
- Set fees, royalties, minimums, reports, audits, and taxes.
- Allocate prosecution, maintenance, enforcement, and defense.
- Define improvements, derivative works, data, and know-how treatment.
- Include warranties, indemnities, liability, confidentiality, and compliance.
- Establish milestones, termination, wind-down, and surviving rights.

##### description_cues
- “Let another party commercialize this technology.”
- “Define where and how the IP can be used.”
- “Set royalties, exclusivity, and enforcement responsibilities.”
- “Control what happens to improvements and sublicenses.”

##### boundary
Not [nondisclosure-agreement]; a license grants affirmative intellectual-property rights, while an NDA restricts disclosure and use of confidential information.

##### checklist_strength
B — Institutionally recognized, with obligations controlled by asset type, jurisdiction, transaction economics, and bargaining position.

#### Token: [invention-disclosure]
##### taxon
Document Genres → Legal and Contractual Documents → Inventor-to-counsel technical disclosure

##### aliases
Invention disclosure form, invention record, patent disclosure

##### use_when
Use this when inventors need to transfer enough technical, chronological, and ownership information for patent counsel or an institutional review committee to evaluate protection. You need facts and alternatives, not polished legal claims.

##### implicit_checklist
- Identify inventors, contributors, affiliations, and funding.
- State the problem, invention, and operating principle.
- Describe embodiments, variants, alternatives, and limitations.
- Include figures, experiments, prototypes, and supporting files.
- Distinguish the invention from known approaches.
- Record conception, reduction to practice, publications, sales, and disclosures.
- Identify collaborators, agreements, and ownership constraints.
- List potential applications and commercial relevance.

##### description_cues
- “Capture the invention for patent counsel.”
- “Record who contributed what and when.”
- “Describe variants before the details are forgotten.”
- “Flag any public disclosure or funding obligations.”

##### boundary
Not [provisional-patent-application]; an invention disclosure transfers facts for legal evaluation, while a provisional application is an official patent filing designed to establish priority.

##### checklist_strength
B — Institutionally recognized, with required fields controlled by the employer, university, counsel, or technology-transfer office.

#### Token: [data-use-agreement]
##### taxon
Document Genres → Legal and Contractual Documents → Controlled data access and processing agreement

##### aliases
DUA, data sharing agreement, data access agreement

##### use_when
Use this when one party provides another with a defined data set under restrictions on purpose, access, processing, security, linkage, retention, and disclosure. You need the legal terms to match the actual data flows and technical controls.

##### implicit_checklist
- Identify provider, recipient, data set, and legal authority.
- Define permitted purpose, users, systems, and processing.
- Classify sensitive, personal, health, regulated, or confidential elements.
- Restrict linkage, reidentification, redistribution, and secondary use.
- Establish security, incident, audit, and access-control obligations.
- Address derived data, outputs, intellectual property, and publication.
- Define retention, deletion, return, and certification.
- Allocate liability, compliance, and breach response.

##### description_cues
- “Let this team use the data only for the approved study.”
- “Control where the data can go and who can see it.”
- “Prevent reidentification or secondary use.”
- “Match the agreement to the actual processing environment.”

##### boundary
Not [nondisclosure-agreement]; a data-use agreement governs a specific data set and its processing lifecycle, while an NDA primarily governs confidentiality.

##### checklist_strength
A — Defined when regulated data, statutory terms, or institutional data-governance rules apply; otherwise B.

#### Token: [change-order]
##### taxon
Document Genres → Legal and Contractual Documents → Authorized contract-scope modification

##### aliases
Contract change order, variation order, modification

##### use_when
Use this when approved work, price, schedule, specifications, or responsibilities must change after agreement. You need one controlled record of the baseline, requested change, impacts, authorization, and revised obligations.

##### implicit_checklist
- Identify the governing contract and affected baseline.
- Describe the requested change and reason.
- State additions, deletions, and unchanged obligations.
- Quantify price, schedule, resource, and risk impacts.
- Address downstream deliverables, interfaces, and dependencies.
- Record negotiation assumptions and reservations.
- Obtain authorized approvals before performance where required.
- Update related schedules, drawings, SOWs, and payment terms.

##### description_cues
- “Modify the signed scope without losing the original baseline.”
- “Record the added work and its cost.”
- “Show how the change affects schedule and deliverables.”
- “Get formal authorization before proceeding.”

##### boundary
Not [statement-of-work]; a change order modifies an existing contractual baseline, while a statement of work establishes the original performance scope.

##### checklist_strength
B — Institutionally recognized, with effect controlled by the governing contract, change clause, procurement rules, and authorized signatories.

## Class: Argument Architecture
> Tokens governing how claims are organized, supported, and sequenced

### Subclass: Claim Structure
> Hierarchy, scope, dependency, and chain relationships between claims

#### Token: [claim-hierarchy]
##### taxon
Argument Architecture → Claim Structure → Ranked claim system

##### aliases
Argument hierarchy, proposition hierarchy

##### use_when
Use this when your document contains one controlling proposition supported by subordinate findings, reasons, and factual statements. You need readers to distinguish the decision-driving claim from supporting and contextual claims.

##### implicit_checklist
- Identify the controlling claim.
- Group subordinate claims by function.
- Mark which claims support, qualify, or depend on others.
- Remove orphan claims without a role.
- Prevent subordinate detail from displacing the main proposition.
- Align headings and summaries with the hierarchy.

##### description_cues
- “Show which point is the main one.”
- “Organize the supporting points under the conclusion they prove.”
- “Stop every paragraph from sounding equally important.”
- “Make the argument readable from top level to detail.”

##### boundary
Not [claim-chain]; a claim hierarchy ranks and nests propositions, while a claim chain emphasizes sequential dependency from one proposition to the next.

##### checklist_strength
C — Practitioner-dependent; name the recipient, decision, and controlling proposition.

#### Token: [claim-scope]
##### taxon
Argument Architecture → Claim Structure → Explicit proposition boundary

##### aliases
Claim boundary, proposition scope

##### use_when
Use this when a statement risks becoming broader than the evidence, population, time period, jurisdiction, configuration, or causal mechanism supports. You need the claim’s exact domain made visible.

##### implicit_checklist
- Identify subject, population, system, or jurisdiction.
- State applicable conditions and configuration.
- Bound time, geography, scale, and data range.
- Distinguish observation, prediction, and generalization.
- Exclude unsupported cases explicitly.
- Keep summaries and conclusions within the same scope.

##### description_cues
- “Say exactly where this conclusion applies.”
- “Stop the result from being generalized too far.”
- “Name the conditions under which the statement is true.”
- “Separate this configuration from all possible versions.”

##### boundary
Not [qualification-scope]; claim scope defines the proposition’s domain, while qualification scope governs the strength and certainty asserted within that domain.

##### checklist_strength
C — Practitioner-dependent; name the evidence base, recipient, and decision consequence.

#### Token: [claim-chain]
##### taxon
Argument Architecture → Claim Structure → Sequential proposition dependency

##### aliases
Reasoning chain, argument chain, inferential chain

##### use_when
Use this when a conclusion depends on several linked propositions that must all hold. You need each transition stated so readers can locate the exact point of disagreement or failure.

##### implicit_checklist
- State each proposition in sequence.
- Identify the evidence supporting each link.
- Make inferential transitions explicit.
- Surface assumptions between links.
- Test whether failure of one link defeats later claims.
- Avoid skipping from raw evidence to remote conclusions.

##### description_cues
- “Show every step from the data to the conclusion.”
- “Identify where the reasoning could break.”
- “Do not jump over unstated assumptions.”
- “Let reviewers challenge one link at a time.”

##### boundary
Not [evidence-chain]; a claim chain links propositions, while an evidence chain traces the custody, provenance, and support path of evidence.

##### checklist_strength
C — Practitioner-dependent; name the conclusion, evidence standard, and reviewing audience.

#### Token: [dependent-claim]
##### taxon
Argument Architecture → Claim Structure → Proposition inheriting another claim’s validity

##### aliases
Subordinate claim, contingent claim

##### use_when
Use this when one conclusion is valid only if another claim has already been accepted. You need the dependency made explicit so a rejected premise does not leave unsupported downstream conclusions in place.

##### implicit_checklist
- Identify the parent claim.
- State the inherited assumptions.
- Explain the added proposition.
- Define what happens if the parent claim fails.
- Avoid repeating support already supplied for the parent.
- Keep dependency references stable across revisions.

##### description_cues
- “This point only follows if the earlier point is true.”
- “Show which conclusion this one depends on.”
- “Do not let a downstream recommendation survive a rejected premise.”
- “Add the new consequence without restating the whole case.”

##### boundary
Not [claim-hierarchy]; a dependent claim expresses a specific logical dependency, while a hierarchy organizes the complete set of claims by level and function.

##### checklist_strength
C — Practitioner-dependent; name the parent claim and the decision affected by dependency failure.

#### Token: [thesis-claim]
##### taxon
Argument Architecture → Claim Structure → Document-controlling proposition

##### aliases
Central claim, governing thesis, principal proposition

##### use_when
Use this when the document must establish one answer, interpretation, position, or explanation. You need a proposition specific enough to be defended and broad enough to organize the whole document.

##### implicit_checklist
- State one controlling proposition.
- Match the proposition to the document’s evidence and scope.
- Distinguish it from the topic or purpose statement.
- Align major sections with parts of the thesis.
- Exclude claims the document does not prove.
- Reconcile the opening and conclusion.

##### description_cues
- “What exactly is this document trying to prove?”
- “Give the whole report one controlling point.”
- “Make every major section contribute to the same conclusion.”
- “Replace the topic sentence with a defensible position.”

##### boundary
Not [decision-claim]; a thesis claim states what the document establishes, while a decision claim states what an authorized reader should decide or approve.

##### checklist_strength
C — Practitioner-dependent; name the audience, evidence base, and proposition being defended.

#### Token: [decision-claim]
##### taxon
Argument Architecture → Claim Structure → Requested adjudicative or executive conclusion

##### aliases
Decision proposition, approval claim, recommendation claim

##### use_when
Use this when the document exists to obtain a go, no-go, approval, funding, selection, clearance, or other explicit decision. You need the requested decision tied to criteria and evidence rather than left implicit.

##### implicit_checklist
- State the exact requested decision.
- Identify the authorized decision-maker.
- Define the criteria governing the decision.
- Connect each criterion to evidence.
- State conditions, reservations, or required actions.
- Distinguish the decision from implementation details.

##### description_cues
- “Tell the committee what it needs to approve.”
- “State the go or no-go question.”
- “Make the requested action explicit.”
- “Tie the recommendation to the decision criteria.”

##### boundary
Not [thesis-claim]; a decision claim requests an authorized action, while a thesis claim establishes a proposition that can exist without a formal decision.

##### checklist_strength
B — Institutionally recognized, with form controlled by the named board, regulator, court, funding panel, or executive authority.

### Subclass: Evidence Architecture
> Coupling of evidence to claims, proof chains, evidence standards, citation function

#### Token: [claim-evidence-matrix]
##### taxon
Argument Architecture → Evidence Architecture → Claim-to-support trace map

##### aliases
Evidence matrix, assertion-evidence table, proof matrix

##### use_when
Use this when reviewers must verify that every material claim has adequate support and every cited item has an argumentative role. You need a visible map connecting claims, sources, evidence strength, gaps, and disposition.

##### implicit_checklist
- Assign stable identifiers to material claims.
- Link each claim to supporting and contradicting evidence.
- Record evidence type, source, date, and quality.
- Identify unsupported, weakly supported, and over-supported claims.
- Mark assumptions and inferential steps.
- Track revisions when claims or sources change.

##### description_cues
- “Show what evidence supports every important statement.”
- “Find claims that have no source.”
- “Explain what each source is doing in the argument.”
- “Create a table reviewers can audit.”

##### boundary
Not [citation-audit]; a claim-evidence matrix maps argumentative support, while a citation audit checks citation presence, accuracy, formatting, and source correspondence.

##### checklist_strength
B — Institutionally recognized, with evidence thresholds controlled by the named reviewer, regulator, court, or decision process.

#### Token: [evidence-chain]
##### taxon
Argument Architecture → Evidence Architecture → Provenance-preserving support sequence

##### aliases
Chain of evidence, evidentiary chain

##### use_when
Use this when a conclusion depends on evidence passing through collection, custody, transformation, analysis, and interpretation. You need each stage documented so authenticity and integrity can be inspected.

##### implicit_checklist
- Identify the original evidence source.
- Record collection method, date, actor, and conditions.
- Preserve custody, access, and transfer history.
- Document transformations, cleaning, calculations, and analysis.
- Link derived outputs to source records.
- Identify integrity checks and anomalies.
- Preserve enough detail for reconstruction.

##### description_cues
- “Show where this evidence came from and what happened to it.”
- “Trace the result back to the original record.”
- “Prove the data was not altered without explanation.”
- “Document every transformation between collection and conclusion.”

##### boundary
Not [claim-chain]; an evidence chain preserves provenance and integrity of support, while a claim chain links propositions and inferences.

##### checklist_strength
A — Defined when legal, forensic, clinical, laboratory, or regulated chain-of-custody requirements apply; otherwise B.

#### Token: [triangulation]
##### taxon
Argument Architecture → Evidence Architecture → Independent-method convergence

##### aliases
Evidence triangulation, methodological triangulation, source triangulation

##### use_when
Use this when one source or method cannot establish the conclusion with sufficient confidence. You need independent evidence streams whose agreement or disagreement reveals robustness.

##### implicit_checklist
- Select evidence sources with genuinely independent failure modes.
- Explain what each method measures.
- Compare convergence and contradiction.
- Avoid counting duplicated or derivative sources as independent.
- Investigate disagreement rather than averaging it away.
- State the confidence gained from convergence.

##### description_cues
- “Check the conclusion using more than one kind of evidence.”
- “Do not rely on a single data source.”
- “See whether interviews, records, and measurements agree.”
- “Use independent methods that fail in different ways.”

##### boundary
Not [corroboration]; triangulation deliberately combines different methods or perspectives, while corroboration confirms a proposition through additional compatible evidence.

##### checklist_strength
C — Practitioner-dependent; name the claim, evidence standard, and independent methods available.

#### Token: [corroboration]
##### taxon
Argument Architecture → Evidence Architecture → Additional confirming support

##### aliases
Confirming evidence, independent confirmation

##### use_when
Use this when an important claim needs confirmation beyond its initial source. You need additional evidence that bears directly on the same proposition without merely repeating the first assertion.

##### implicit_checklist
- Identify the claim requiring confirmation.
- Select a source with independent access or origin.
- Verify that the second source addresses the same proposition.
- Compare timing, scope, and conditions.
- Record contradictions and unresolved discrepancies.
- Avoid circular citation or common-source dependence.

##### description_cues
- “Find another source that confirms this.”
- “Do not rely on one witness or one report.”
- “Check whether an independent record says the same thing.”
- “Rule out copied or circular support.”

##### boundary
Not [triangulation]; corroboration adds confirmation of the same proposition, while triangulation combines distinct methods or perspectives to test robustness.

##### checklist_strength
C — Practitioner-dependent; name the consequence of error and the required independence between sources.

#### Token: [citation-function]
##### taxon
Argument Architecture → Evidence Architecture → Explicit rhetorical role of a reference

##### aliases
Citation role, reference function

##### use_when
Use this when references are present but their purpose is unclear. You need each citation to perform a defined function such as attribution, support, contrast, method inheritance, definition, provenance, or further reading.

##### implicit_checklist
- Identify the proposition associated with the citation.
- Classify the citation’s argumentative role.
- Place the citation beside the claim it supports.
- Distinguish primary evidence from secondary commentary.
- Avoid decorative clusters of unrelated sources.
- Clarify when a source is cited for disagreement or limitation.

##### description_cues
- “Explain why this source is cited here.”
- “Stop attaching five references to a vague paragraph.”
- “Separate sources that prove the point from sources that give background.”
- “Put each citation next to the exact statement it supports.”

##### boundary
Not [citation-completeness]; citation function defines what a reference does, while citation completeness checks whether all source-dependent statements are cited.

##### checklist_strength
C — Practitioner-dependent; name the publication standard, audience, and evidentiary purpose.

#### Token: [burden-of-proof]
##### taxon
Argument Architecture → Evidence Architecture → Required support threshold

##### aliases
Evidence threshold, proof burden, standard of proof

##### use_when
Use this when the strength of evidence required depends on the consequence of accepting the claim. You need to state who must prove what, against which threshold, and with what treatment of uncertainty.

##### implicit_checklist
- Identify the proposition requiring proof.
- Assign the burden to the responsible party.
- State the governing evidence threshold.
- Match evidence quality to consequence and risk.
- Address contrary evidence and unresolved uncertainty.
- Prevent stronger conclusions than the threshold supports.

##### description_cues
- “How much evidence is enough for this decision?”
- “Who has to prove the point?”
- “Use a stricter standard because the consequence is serious.”
- “Do not treat plausibility as proof.”

##### boundary
Not [confidence-calibration]; burden of proof defines the external threshold for acceptance, while confidence calibration expresses the writer’s warranted degree of certainty.

##### checklist_strength
A — Defined when law, regulation, policy, or a named review procedure supplies the standard; otherwise B.

### Subclass: Logical Structure
> Necessary and sufficient conditions, hedging discipline, confidence calibration

#### Token: [necessary-condition]
##### taxon
Argument Architecture → Logical Structure → Required prerequisite proposition

##### aliases
Prerequisite condition, required condition

##### use_when
Use this when an outcome cannot occur unless a particular fact, state, or criterion holds. You need to prevent readers from mistaking a required condition for a guarantee of success.

##### implicit_checklist
- State the outcome under analysis.
- Identify the required condition.
- Explain why absence defeats the outcome.
- Distinguish the condition from sufficient conditions.
- Test exceptions and hidden substitutes.
- Reflect the distinction in recommendations.

##### description_cues
- “This must be true before the plan can work.”
- “Without this, the outcome is impossible.”
- “Do not say this requirement alone guarantees success.”
- “Identify the prerequisite that cannot be skipped.”

##### boundary
Not [sufficient-condition]; a necessary condition must be present but does not by itself guarantee the outcome.

##### checklist_strength
C — Practitioner-dependent; name the outcome, governing model, and decision consequence.

#### Token: [sufficient-condition]
##### taxon
Argument Architecture → Logical Structure → Outcome-guaranteeing proposition

##### aliases
Decisive condition, adequate condition

##### use_when
Use this when satisfying a defined condition is enough to establish the conclusion or trigger the decision. You need to show that no additional unstated requirement remains.

##### implicit_checklist
- State the condition and resulting outcome.
- Demonstrate why the condition guarantees the outcome.
- Identify scope and assumptions.
- Test counterexamples.
- Distinguish optional supporting evidence.
- Align the decision rule with the condition.

##### description_cues
- “If this is true, the decision follows.”
- “Show that no additional requirement is needed.”
- “Define the condition that is enough by itself.”
- “Test whether any counterexample survives.”

##### boundary
Not [necessary-condition]; a sufficient condition guarantees the outcome when present, while a necessary condition is merely required.

##### checklist_strength
C — Practitioner-dependent; name the decision rule, assumptions, and authority accepting the condition.

#### Token: [assumption-ledger]
##### taxon
Argument Architecture → Logical Structure → Controlled inventory of unproven premises

##### aliases
Assumption register, premise ledger

##### use_when
Use this when conclusions depend on facts, forecasts, conditions, or relationships that have not been directly established. You need assumptions made visible, testable, owned, and revisable.

##### implicit_checklist
- Assign identifiers to material assumptions.
- State each assumption precisely.
- Record source, owner, rationale, and status.
- Link assumptions to dependent claims and calculations.
- Define validation or falsification methods.
- Rank sensitivity and consequence of failure.
- Update dependent conclusions when assumptions change.

##### description_cues
- “List what we are taking for granted.”
- “Show which conclusions break if an assumption is wrong.”
- “Separate known facts from working premises.”
- “Track who must validate each uncertain input.”

##### boundary
Not [limitations]; an assumption ledger records premises used in the analysis, while limitations describe constraints on interpretation or execution.

##### checklist_strength
B — Institutionally recognized in engineering, planning, finance, and assurance processes, with fields controlled by the named recipient.

#### Token: [confidence-calibration]
##### taxon
Argument Architecture → Logical Structure → Evidence-matched certainty expression

##### aliases
Certainty calibration, confidence language

##### use_when
Use this when the document must communicate how strongly evidence supports each conclusion. You need language and, where appropriate, numeric ranges that neither overstate weak evidence nor obscure strong evidence.

##### implicit_checklist
- Define confidence categories or probability ranges.
- Match certainty language to evidence quality.
- Separate aleatory variability from knowledge uncertainty.
- Record reasons for low or high confidence.
- Maintain consistency across text, tables, and summaries.
- Avoid categorical language unsupported by the record.

##### description_cues
- “Say how sure we are and why.”
- “Stop sounding certain when the evidence is weak.”
- “Distinguish likely from demonstrated.”
- “Use the same certainty language throughout.”

##### boundary
Not [burden-of-proof]; confidence calibration expresses evidentiary certainty, while burden of proof defines the threshold required for acceptance or action.

##### checklist_strength
A — Defined when a named intelligence, scientific, regulatory, or risk framework supplies confidence terminology; otherwise C.

#### Token: [qualification-scope]
##### taxon
Argument Architecture → Logical Structure → Controlled strength and condition of assertion

##### aliases
Claim qualification, assertion qualification

##### use_when
Use this when a proposition is directionally supported but requires conditions, exceptions, or degree limits. You need qualification attached to the exact claim rather than buried in a distant disclaimer.

##### implicit_checklist
- Identify the unqualified proposition.
- State the condition, exception, or degree limit.
- Place qualification beside the claim.
- Preserve the core conclusion without evasive language.
- Apply the same qualification in summaries.
- Remove qualifiers unsupported by actual uncertainty.

##### description_cues
- “State the conclusion, but include the condition that limits it.”
- “Do not hide the exception in a footnote.”
- “Avoid both overstatement and vague caution.”
- “Say exactly how strong the assertion is.”

##### boundary
Not [claim-scope]; qualification scope controls assertion strength and conditions, while claim scope defines the domain to which the proposition applies.

##### checklist_strength
C — Practitioner-dependent; name the evidence, consequence, and recipient’s tolerance for uncertainty.

#### Token: [causal-argument]
##### taxon
Argument Architecture → Logical Structure → Mechanism-supported cause-and-effect case

##### aliases
Causal case, causal inference argument

##### use_when
Use this when the document must show that one factor produced or materially contributed to an outcome. You need more than temporal sequence or correlation; you need mechanism, counterfactual reasoning, and treatment of alternatives.

##### implicit_checklist
- Define cause, outcome, population, and time order.
- Present the proposed mechanism.
- Establish temporal precedence and covariation.
- Address confounders, selection effects, and reverse causation.
- Compare plausible alternative explanations.
- Use counterfactual, experimental, quasi-experimental, or mechanistic evidence.
- Bound the attributable effect and uncertainty.

##### description_cues
- “Show that this caused the result, not merely happened before it.”
- “Explain the mechanism.”
- “Rule out other reasons the outcome changed.”
- “State how much of the effect can be attributed to this factor.”

##### boundary
Not [alternative-explanation]; a causal argument establishes the preferred cause, while alternative-explanation analysis inventories and tests competing accounts.

##### checklist_strength
A — Defined when a named scientific, legal, epidemiological, or regulatory causal framework applies; otherwise C.

### Subclass: Objection Architecture
> Anticipated objections, preemptive rebuttals, reviewer modeling, decision criteria

#### Token: [anticipated-objection]
##### taxon
Argument Architecture → Objection Architecture → Preidentified challenge to a claim

##### aliases
Foreseeable objection, expected challenge

##### use_when
Use this when a knowledgeable reader is likely to challenge a premise, method, source, interpretation, cost, or consequence. You need the challenge represented fairly before it appears in review.

##### implicit_checklist
- Identify the strongest plausible objection.
- Attribute it to a realistic reviewer perspective.
- State the objection without weakening or caricaturing it.
- Link it to the affected claim.
- Determine whether evidence, revision, concession, or escalation is required.
- Track unresolved objections.

##### description_cues
- “What will a skeptical reviewer attack first?”
- “State the strongest case against this point.”
- “Do not wait for the committee to discover the weakness.”
- “Identify which claim each objection threatens.”

##### boundary
Not [preemptive-rebuttal]; an anticipated objection states the challenge, while a preemptive rebuttal supplies the answer.

##### checklist_strength
C — Practitioner-dependent; name the reviewer, decision, and likely basis of challenge.

#### Token: [preemptive-rebuttal]
##### taxon
Argument Architecture → Objection Architecture → Evidence-backed answer placed before review

##### aliases
Prebuttal, anticipatory response

##### use_when
Use this when a predictable objection can be answered directly inside the document. You need to acknowledge the concern, answer it with evidence or reasoning, and avoid defensive overreaction.

##### implicit_checklist
- State the objection accurately.
- Concede valid portions.
- Present the relevant evidence or distinction.
- Explain why the main claim survives.
- Bound remaining uncertainty.
- Place the response where the objection naturally arises.

##### description_cues
- “Answer the reviewer’s likely criticism before they raise it.”
- “Acknowledge the weakness and explain why it is not fatal.”
- “Do not pretend the objection does not exist.”
- “Use evidence rather than reassurance.”

##### boundary
Not [anticipated-objection]; a preemptive rebuttal resolves or contains an identified challenge rather than merely listing it.

##### checklist_strength
C — Practitioner-dependent; name the reviewing audience and the consequence of leaving the objection unanswered.

#### Token: [reviewer-model]
##### taxon
Argument Architecture → Objection Architecture → Explicit evaluator decision model

##### aliases
Audience model, evaluator model, review persona

##### use_when
Use this when the document will be judged by people with known expertise, incentives, criteria, and time constraints. You need the argument shaped around how those reviewers actually decide.

##### implicit_checklist
- Identify reviewer roles and authority.
- Map expertise, incentives, concerns, and likely objections.
- Record formal and informal decision criteria.
- Estimate available attention and required detail.
- Distinguish primary from secondary audiences.
- Align evidence order and terminology with reviewer needs.

##### description_cues
- “Write for the people who will approve or reject this.”
- “Account for what each committee member cares about.”
- “Use the detail level the reviewers can evaluate.”
- “Organize the document around their decision process.”

##### boundary
Not [reviewer-alignment]; a reviewer model describes the evaluator, while reviewer alignment is the register and presentation strategy derived from that model.

##### checklist_strength
B — Institutionally recognized when a formal review panel or process exists; otherwise C with a named recipient.

#### Token: [decision-criteria]
##### taxon
Argument Architecture → Objection Architecture → Explicit evaluative rule set

##### aliases
Evaluation criteria, selection criteria, approval criteria

##### use_when
Use this when readers must compare evidence against stated thresholds or priorities. You need the rules of judgment established before the recommendation is presented.

##### implicit_checklist
- Identify the decision to be made.
- Define criteria and disqualifying conditions.
- State weights, thresholds, and priority order.
- Explain the source or authority for each criterion.
- Link evidence to each criterion.
- Address conflicts and tradeoffs between criteria.
- Record unmet criteria and required conditions.

##### description_cues
- “What rules will the committee use to decide?”
- “State the pass and fail conditions.”
- “Show how the recommendation scores against each factor.”
- “Do not change the criteria after seeing the result.”

##### boundary
Not [claim-evidence-matrix]; decision criteria define how evidence will be judged, while the matrix maps evidence to claims.

##### checklist_strength
A — Defined when supplied by regulation, solicitation, standard, or formal review procedure; otherwise B.

#### Token: [risk-counterargument]
##### taxon
Argument Architecture → Objection Architecture → Response to downside-based challenge

##### aliases
Risk rebuttal, mitigation argument

##### use_when
Use this when a proposal faces opposition because of safety, cost, schedule, liability, uncertainty, or implementation risk. You need to show whether the risk is accepted, reduced, transferred, monitored, or fatal.

##### implicit_checklist
- State the risk and affected objective.
- Estimate likelihood, consequence, and uncertainty.
- Identify preventive and mitigative controls.
- Present evidence that controls are feasible.
- Define residual risk and acceptance authority.
- Compare risk with alternatives and inaction.
- Specify triggers for reassessment or termination.

##### description_cues
- “Answer the concern that this is too risky.”
- “Show what controls reduce the downside.”
- “State who accepts the remaining risk.”
- “Compare the risk with doing nothing.”

##### boundary
Not [preemptive-rebuttal]; a risk counterargument specifically addresses downside and control logic, while a preemptive rebuttal can answer any anticipated objection.

##### checklist_strength
A — Defined when a named safety, financial, regulatory, or risk-management framework governs acceptance; otherwise B.

#### Token: [alternative-explanation]
##### taxon
Argument Architecture → Objection Architecture → Competing account analysis

##### aliases
Rival hypothesis, competing explanation

##### use_when
Use this when the same evidence can support more than one interpretation or cause. You need to state plausible rivals and show why the preferred explanation fits the evidence better.

##### implicit_checklist
- Identify credible competing explanations.
- State predictions each explanation makes.
- Compare each prediction with observed evidence.
- Identify discriminating tests or missing data.
- Avoid dismissing rivals by authority or rhetoric.
- Preserve unresolved alternatives where evidence remains insufficient.

##### description_cues
- “What else could explain these results?”
- “Compare the leading interpretations.”
- “Show which evidence separates one explanation from another.”
- “Do not treat the first plausible story as the answer.”

##### boundary
Not [causal-argument]; alternative-explanation analysis compares rival accounts, while a causal argument assembles the positive case for one cause.

##### checklist_strength
C — Practitioner-dependent; name the evidentiary standard, candidate explanations, and decision consequence.

## Class: Section Tokens
> Tokens governing the function, sequence, and internal logic of document sections

### Subclass: Opening Structures
> Abstracts, executive summaries, specific aims, problem statements, thesis statements

#### Token: [abstract]
##### taxon
Section Tokens → Opening Structures → Self-contained scholarly summary

##### aliases
Article abstract, technical abstract, synopsis

##### use_when
Use this when readers need to determine the paper’s question, method, principal results, and conclusion without reading the full text. You need a compressed factual representation of the completed work, not promotional copy.

##### implicit_checklist
- State context and objective.
- Identify design, method, or approach.
- Report principal quantitative or qualitative results.
- State the supported conclusion.
- Match claims and numbers in the full text.
- Follow structured or unstructured format requirements.
- Avoid citations and undefined abbreviations unless permitted.

##### description_cues
- “Summarize the whole paper in one short section.”
- “Let readers decide whether the study is relevant.”
- “Include the actual main result, not only the topic.”
- “Make the summary match the completed manuscript.”

##### boundary
Not [executive-summary]; an abstract summarizes scholarly content for discovery and review, while an executive summary supports a decision and includes implications or recommendations.

##### checklist_strength
A — Defined by the target journal, conference, repository, or reporting guideline.

#### Token: [executive-summary]
##### taxon
Section Tokens → Opening Structures → Decision-oriented document condensation

##### aliases
Management summary, leadership summary

##### use_when
Use this when a decision-maker needs the issue, evidence, implications, recommendation, and required action without reading the full document first. You need a standalone decision surface rather than a table of contents in prose.

##### implicit_checklist
- State the decision context and requested action.
- Summarize material findings and evidence.
- Identify consequences, risks, and alternatives.
- Present the recommendation and rationale.
- State conditions, owners, and next steps.
- Preserve consistency with the body and appendices.
- Exclude nonmaterial technical detail.

##### description_cues
- “Give leadership everything needed to decide.”
- “Summarize the findings and recommendation on the first page.”
- “Make this stand alone for a busy executive.”
- “Include the consequences of acting and not acting.”

##### boundary
Not [abstract]; an executive summary is organized around a decision and action, while an abstract summarizes scholarly content and results.

##### checklist_strength
B — Institutionally recognized, with content controlled by the named executive, board, agency, or approval process.

#### Token: [specific-aims]
##### taxon
Section Tokens → Opening Structures → Grant research objective architecture

##### aliases
Aims page, research aims

##### use_when
Use this when a research proposal needs a compact statement of the problem, long-term goal, central hypothesis, objectives, and linked aims. You need aims that are independently meaningful yet collectively resolve the proposed question.

##### implicit_checklist
- Establish the unmet need or knowledge gap.
- State the long-term goal and proposal objective.
- Present the central hypothesis or organizing premise.
- Define distinct, testable aims.
- Explain rationale, expected outcomes, and impact.
- Avoid aims whose failure collapses every later aim.
- Align aims with approach, milestones, and budget.

##### description_cues
- “Fit the whole research plan onto the aims page.”
- “State the hypothesis and the experiments that test it.”
- “Make each aim meaningful without making them unrelated.”
- “Show what changes if the project succeeds.”

##### boundary
Not [problem-statement]; specific aims convert a research problem into a coordinated set of funded objectives, while a problem statement defines the gap without prescribing the complete research architecture.

##### checklist_strength
A — Defined by the named funding agency, opportunity, and review criteria.

#### Token: [problem-statement]
##### taxon
Section Tokens → Opening Structures → Bounded gap and consequence definition

##### aliases
Need statement, issue statement, challenge definition

##### use_when
Use this when the document must establish what is wrong, missing, constrained, or unresolved before proposing a response. You need the affected population or system, evidence of the gap, consequences, and scope.

##### implicit_checklist
- Define the current and desired states.
- Quantify the gap where evidence permits.
- Identify affected actors, systems, or outcomes.
- Establish consequences and urgency.
- Distinguish causes from symptoms.
- Bound the problem by scope and exclusions.
- Avoid embedding an untested solution in the definition.

##### description_cues
- “Explain exactly what problem must be solved.”
- “Show the gap between current and required performance.”
- “State who is affected and what happens if nothing changes.”
- “Do not define the problem as ‘we need my preferred solution.’”

##### boundary
Not [thesis-statement]; a problem statement defines the gap requiring attention, while a thesis statement presents the proposition the document will establish.

##### checklist_strength
C — Practitioner-dependent; name the affected decision, recipient, and evidence threshold.

#### Token: [thesis-statement]
##### taxon
Section Tokens → Opening Structures → Compact declaration of the controlling claim

##### aliases
Central proposition, thesis sentence

##### use_when
Use this when readers need to know the document’s principal conclusion or position at the outset. You need one defensible statement that controls the argument and can be tested against the body.

##### implicit_checklist
- State a specific and contestable proposition.
- Match the proposition to document scope.
- Avoid replacing the claim with a topic announcement.
- Preview the argument’s organizing logic.
- Preserve wording or meaning through the conclusion.
- Remove unsupported compound claims.

##### description_cues
- “State the main point in one sentence.”
- “Tell the reader what the document will prove.”
- “Replace ‘this paper discusses’ with an actual position.”
- “Make the body answer to one proposition.”

##### boundary
Not [scope-and-purpose]; a thesis statement asserts what the document establishes, while scope and purpose define why the document exists and what it covers.

##### checklist_strength
C — Practitioner-dependent; name the audience and proposition to be established.

#### Token: [scope-and-purpose]
##### taxon
Section Tokens → Opening Structures → Document mandate and coverage definition

##### aliases
Purpose and scope, document scope

##### use_when
Use this when readers need to know why the document exists, what subjects or systems it covers, and what lies outside it. You need to prevent later disagreement about mandate and applicability.

##### implicit_checklist
- State the document’s purpose.
- Identify intended users and decisions.
- Define included systems, activities, periods, and jurisdictions.
- State explicit exclusions.
- Identify controlling authority or request.
- Explain relationships to related documents.
- Keep conclusions within the declared boundary.

##### description_cues
- “Explain what this document is for.”
- “State what is included and excluded.”
- “Tell readers which systems and time periods are covered.”
- “Prevent later arguments about whether a topic was in scope.”

##### boundary
Not [problem-statement]; scope and purpose define the document’s mandate and coverage, while a problem statement establishes the substantive gap or issue.

##### checklist_strength
B — Institutionally recognized, with boundaries controlled by the sponsor, contract, standard, or review authority.

### Subclass: Body Structures
> Background, prior art, methodology, approach, results, analysis, discussion

#### Token: [background]
##### taxon
Section Tokens → Body Structures → Context necessary to understand the document

##### aliases
Context, technical background, contextual overview

##### use_when
Use this when readers lack the historical, scientific, technical, institutional, or operational context needed to evaluate later claims. You need only the context that changes interpretation, not a general encyclopedia entry.

##### implicit_checklist
- Identify prerequisite concepts and history.
- Define the current state and relevant actors.
- Select context directly connected to later claims.
- Distinguish established facts from disputed interpretations.
- Cite authoritative and primary sources.
- End with the gap or transition to the document’s work.

##### description_cues
- “Give readers enough context to understand the problem.”
- “Explain how the field or system reached its current state.”
- “Include only background that affects the argument.”
- “Lead from what is known to what remains unresolved.”

##### boundary
Not [state-of-the-art]; background supplies necessary context, while state of the art evaluates the current technical frontier and best available capabilities.

##### checklist_strength
C — Practitioner-dependent; name the audience’s prior knowledge and the decision the context supports.

#### Token: [state-of-the-art]
##### taxon
Section Tokens → Body Structures → Current capability frontier assessment

##### aliases
Current state of the art, technology landscape

##### use_when
Use this when the document must establish the best currently demonstrated methods, systems, or performance. You need comparable evidence, maturity, limitations, and unresolved gaps rather than a chronological literature list.

##### implicit_checklist
- Define the capability or performance dimension.
- Identify leading methods, products, or demonstrations.
- Compare results under compatible conditions.
- Distinguish laboratory, prototype, and deployed maturity.
- Identify known limitations and bottlenecks.
- State the frontier and evidence date.
- Connect the gap to the proposed contribution.

##### description_cues
- “Show the best that currently exists.”
- “Compare leading approaches on the same dimensions.”
- “Separate prototypes from deployed systems.”
- “Establish the performance frontier before claiming novelty.”

##### boundary
Not [prior-art-analysis]; state of the art maps current technical capability, while prior-art analysis evaluates legally or strategically relevant disclosures against claimed novelty.

##### checklist_strength
B — Institutionally recognized, with comparison criteria controlled by the named discipline, reviewer, or technology decision.

#### Token: [prior-art-analysis]
##### taxon
Section Tokens → Body Structures → Novelty-relevant disclosure comparison

##### aliases
Prior art review, patentability landscape analysis

##### use_when
Use this when you need to compare an invention or technical claim against earlier public disclosures. You need element-by-element analysis of what each reference teaches, when it became available, and how it affects novelty or inventive step.

##### implicit_checklist
- Define the relevant claim concepts or invention elements.
- Record search scope, dates, classifications, and databases.
- Identify publication and priority dates.
- Summarize each reference accurately.
- Map disclosed elements to the proposed claims.
- Distinguish explicit, inherent, and combinable teachings.
- Identify gaps, differentiators, and search limitations.
- Avoid legal conclusions unsupported by counsel or jurisdiction.

##### description_cues
- “Find what was already publicly disclosed before this invention.”
- “Compare each patent reference with the invention’s elements.”
- “Show what remains novel.”
- “Record the search limits and relevant dates.”

##### boundary
Not [state-of-the-art]; prior-art analysis is organized around disclosure, dates, and claim elements, while state of the art is organized around current technical capability.

##### checklist_strength
A — Defined by applicable patent law, examination practice, and the jurisdictional novelty or inventive-step standard.

#### Token: [methodology]
##### taxon
Section Tokens → Body Structures → Reproducible method and design account

##### aliases
Methods, research methods, experimental methods

##### use_when
Use this when readers must evaluate how evidence was generated, selected, measured, or analyzed. You need enough detail to reproduce the work or audit methodological validity.

##### implicit_checklist
- Define design, population, sample, materials, and setting.
- State inclusion, exclusion, assignment, and controls.
- Describe procedures, instruments, and calibration.
- Define variables, outcomes, and measurement methods.
- Present statistical or analytical methods.
- Address bias, missing data, ethics, and deviations.
- Identify software, versions, protocols, and data availability.

##### description_cues
- “Explain exactly how the study was conducted.”
- “Give another team enough detail to reproduce it.”
- “Show how subjects, samples, and measurements were selected.”
- “State the analysis before interpreting the results.”

##### boundary
Not [technical-approach]; methodology explains how evidence is generated and analyzed, while technical approach explains how a proposed objective will be achieved.

##### checklist_strength
A — Defined by disciplinary reporting guidelines, protocol standards, ethics requirements, and the target publisher.

#### Token: [technical-approach]
##### taxon
Section Tokens → Body Structures → Proposed execution mechanism and work logic

##### aliases
Approach, technical plan, solution approach

##### use_when
Use this when a proposal or plan must explain how objectives will be achieved. You need tasks, mechanisms, dependencies, risks, milestones, and fallback paths tied to measurable outcomes.

##### implicit_checklist
- Link each objective to technical tasks.
- Explain the operating principle or solution mechanism.
- Define inputs, outputs, dependencies, and interfaces.
- Present milestones, metrics, and decision gates.
- Identify technical risks and mitigation experiments.
- Describe alternatives and fallback paths.
- Align resources, schedule, and team roles.

##### description_cues
- “Explain how the team will accomplish the objective.”
- “Break the work into technical tasks and milestones.”
- “Show the mechanism, risks, and fallback plan.”
- “Connect the proposed work to measurable results.”

##### boundary
Not [methodology]; a technical approach defines future execution toward an objective, while methodology documents the design used to generate or analyze evidence.

##### checklist_strength
B — Institutionally recognized, with obligations controlled by the named sponsor, solicitation, program, or review authority.

#### Token: [results]
##### taxon
Section Tokens → Body Structures → Observed outcome presentation

##### aliases
Findings, experimental results, study results

##### use_when
Use this when the document must present what was observed before explaining what it means. You need complete, ordered evidence tied to the stated methods and outcomes.

##### implicit_checklist
- Report participant, sample, or execution flow.
- Present primary outcomes before secondary outcomes.
- Include effect sizes, uncertainty, and relevant raw counts.
- Match tables and figures to textual statements.
- Report negative, null, anomalous, and adverse findings.
- Avoid interpretation that belongs in analysis or discussion.
- Reconcile results with preregistered or planned analyses.

##### description_cues
- “State what happened without interpreting it yet.”
- “Include the null and negative findings.”
- “Report the numbers behind the conclusion.”
- “Keep tables, figures, and text consistent.”

##### boundary
Not [analysis]; results present observed outputs, while analysis transforms or interprets those outputs to answer a question.

##### checklist_strength
A — Defined by the study protocol, analysis plan, reporting guideline, and target publisher or regulator.

#### Token: [analysis]
##### taxon
Section Tokens → Body Structures → Evidence transformation and inferential examination

##### aliases
Analytical findings, evaluation, interpretation analysis

##### use_when
Use this when raw observations must be compared, modeled, decomposed, or evaluated to answer the document’s question. You need methods, assumptions, calculations, uncertainty, and inferential steps exposed.

##### implicit_checklist
- State the analytical question.
- Identify data, assumptions, and transformations.
- Apply declared methods consistently.
- Present calculations, comparisons, models, or coding logic.
- Test sensitivity and alternative specifications.
- Separate analytical output from broader implications.
- Preserve traceability to source evidence.

##### description_cues
- “Show how the raw data leads to the finding.”
- “Compare the scenarios and calculate the difference.”
- “Expose the assumptions behind the model.”
- “Test whether the conclusion changes under another specification.”

##### boundary
Not [discussion]; analysis derives findings from evidence, while discussion places those findings in context and explains implications.

##### checklist_strength
A — Defined when governed by a protocol, statistical analysis plan, engineering standard, or regulatory method; otherwise B.

#### Token: [discussion]
##### taxon
Section Tokens → Body Structures → Contextual interpretation of findings

##### aliases
Interpretation, discussion of findings

##### use_when
Use this when readers need to understand what the results mean relative to the question, prior work, mechanisms, limitations, and practical consequences. You need interpretation bounded by the actual evidence.

##### implicit_checklist
- Restate the principal findings without repeating the results section.
- Explain how findings answer the research or decision question.
- Compare results with prior evidence.
- Discuss mechanisms and alternative explanations.
- Address limitations and uncertainty.
- State practical, theoretical, or policy implications.
- Avoid claims beyond the study or analysis scope.

##### description_cues
- “Explain what the results mean.”
- “Compare the findings with earlier work.”
- “Discuss why the result occurred and what follows from it.”
- “Keep the implications within the evidence.”

##### boundary
Not [analysis]; discussion interprets and contextualizes analytical findings, while analysis performs the transformations and comparisons that produce them.

##### checklist_strength
B — Institutionally recognized, with expectations controlled by the target publisher, discipline, regulator, or reviewer.

### Subclass: Closing Structures
> Conclusions, recommendations, future work, calls to action

#### Token: [conclusion]
##### taxon
Section Tokens → Closing Structures → Final evidence-bounded answer

##### aliases
Concluding section, final conclusion

##### use_when
Use this when the document must close by answering its governing question or restating its established proposition. You need synthesis, not a new argument or a paragraph-by-paragraph recap.

##### implicit_checklist
- Answer the central question directly.
- Synthesize the decisive evidence.
- Preserve claim scope and confidence.
- State implications supported by the body.
- Avoid introducing new evidence.
- Reconcile with the abstract or executive summary.
- Identify unresolved matters where material.

##### description_cues
- “State the final answer the document supports.”
- “Bring the evidence together without repeating every section.”
- “Do not introduce a new argument at the end.”
- “Keep the conclusion within the demonstrated scope.”

##### boundary
Not [recommendation-set]; a conclusion states what the evidence establishes, while recommendations state what should be done.

##### checklist_strength
C — Practitioner-dependent; name the central question, evidence standard, and recipient.

#### Token: [recommendation-set]
##### taxon
Section Tokens → Closing Structures → Prioritized action portfolio

##### aliases
Recommendations, proposed actions, action recommendations

##### use_when
Use this when evidence must be converted into specific actions for an authorized recipient. You need each recommendation tied to a finding, owner, priority, timing, and expected effect.

##### implicit_checklist
- Link every recommendation to a documented finding.
- State the action and intended outcome.
- Assign owner or responsible role.
- Set priority, timing, dependencies, and resources.
- Identify risks and prerequisites.
- Define completion and effectiveness measures.
- Separate mandatory, conditional, and optional actions.

##### description_cues
- “Tell the responsible people what to do next.”
- “Prioritize the actions by impact and urgency.”
- “Connect every action to a finding.”
- “Define who owns each recommendation and how closure is proven.”

##### boundary
Not [call-to-action]; a recommendation set is an evidence-based portfolio of actions, while a call to action is a focused rhetorical request for immediate response.

##### checklist_strength
B — Institutionally recognized, with action authority and closure rules controlled by the named recipient or governance process.

#### Token: [future-work]
##### taxon
Section Tokens → Closing Structures → Bounded next-investigation agenda

##### aliases
Further research, next steps for research

##### use_when
Use this when completed work reveals unanswered questions, validation needs, scale-up tasks, or promising extensions. You need a prioritized agenda grounded in actual limitations and findings, not a generic wish list.

##### implicit_checklist
- Link proposed work to a documented gap or limitation.
- Explain why the next step matters.
- Define the question, experiment, or development task.
- Prioritize by value, dependency, and feasibility.
- Distinguish required validation from optional expansion.
- Avoid proposing work already completed in the document.

##### description_cues
- “What should be investigated next?”
- “Turn the unresolved gaps into concrete follow-on work.”
- “Prioritize validation before expansion.”
- “Do not end with ‘more research is needed’ without saying what.”

##### boundary
Not [recommendation-set]; future work defines a research or development agenda, while recommendations direct operational or policy action.

##### checklist_strength
C — Practitioner-dependent; name the research program, sponsor, technical objective, or receiving team.

#### Token: [call-to-action]
##### taxon
Section Tokens → Closing Structures → Immediate reader response request

##### aliases
Action request, response prompt

##### use_when
Use this when the document must cause a defined reader to take one immediate next action. You need the request, reason, method, and timing stated without diffusing attention across multiple goals.

##### implicit_checklist
- Name the requested action.
- Identify the responsible reader.
- State why action is required.
- Provide deadline or trigger.
- Explain the response mechanism.
- Remove competing or ambiguous requests.
- State the consequence of inaction where relevant.

##### description_cues
- “Tell the reader exactly what to do now.”
- “Ask for the approval, signature, submission, or response.”
- “Give a deadline and a clear method.”
- “End with one unmistakable next action.”

##### boundary
Not [decision-request]; a call to action can request any immediate response, while a decision request specifically seeks an authorized adjudication or approval.

##### checklist_strength
C — Practitioner-dependent; name the recipient, action, timing, and consequence.

#### Token: [limitations]
##### taxon
Section Tokens → Closing Structures → Interpretation and execution constraint disclosure

##### aliases
Study limitations, analysis limitations, constraints

##### use_when
Use this when readers need to understand where methods, data, design, access, or assumptions restrict the conclusions. You need material limitations connected to their actual effect on interpretation.

##### implicit_checklist
- Identify methodological, data, scope, and operational constraints.
- Explain the direction and magnitude of possible effect.
- Distinguish limitations from ordinary uncertainty.
- State mitigations already applied.
- Identify conclusions most affected.
- Avoid generic disclaimers without consequences.
- Connect material gaps to future work or decision conditions.

##### description_cues
- “State what this work cannot establish.”
- “Explain how missing data or design choices affect the conclusion.”
- “Do not use a generic disclaimer.”
- “Show which findings remain reliable despite the constraint.”

##### boundary
Not [assumption-ledger]; limitations describe constraints affecting interpretation, while an assumption ledger records premises on which analysis depends.

##### checklist_strength
B — Institutionally recognized, with disclosure expectations controlled by the target publisher, regulator, auditor, or reviewer.

#### Token: [decision-request]
##### taxon
Section Tokens → Closing Structures → Formal request for authorized determination

##### aliases
Approval request, adjudication request, decision ask

##### use_when
Use this when the document must end with a formal choice by a board, regulator, executive, committee, or contracting authority. You need the options, recommendation, conditions, and required record of decision made explicit.

##### implicit_checklist
- Identify the decision authority.
- State the exact decision and available options.
- Present the recommended option.
- Summarize decisive criteria and evidence.
- State conditions, reservations, and required follow-up.
- Specify decision deadline and recording method.
- Distinguish approval from implementation authorization.

##### description_cues
- “Ask the board for a go or no-go.”
- “State exactly what must be approved.”
- “Present the options and recommended choice.”
- “Record any conditions attached to the decision.”

##### boundary
Not [call-to-action]; a decision request seeks a formal authorized determination, while a call to action can request a routine or informal next step.

##### checklist_strength
B — Institutionally recognized, with form controlled by the named authority and decision procedure.

### Subclass: Supporting Structures
> Appendices, bibliographies, glossaries, cross-references, acronym lists

#### Token: [appendix]
##### taxon
Section Tokens → Supporting Structures → Necessary supplementary content partition

##### aliases
Annex, supplement, attachment

##### use_when
Use this when material is necessary for verification, reproduction, compliance, or reference but would interrupt the main narrative. You need the appendix integrated through stable references rather than used as a dumping ground.

##### implicit_checklist
- Define the appendix’s function.
- Include material necessary but not central to narrative flow.
- Assign stable labels and titles.
- Reference the appendix from relevant body sections.
- Preserve numbering, terminology, and version consistency.
- Distinguish normative from informative appendices.
- Remove unrelated surplus material.

##### description_cues
- “Move the detailed tables out of the main narrative.”
- “Keep the evidence available without breaking readability.”
- “Put supporting calculations where reviewers can verify them.”
- “Reference the supplementary material from the exact claim.”

##### boundary
Not [evidence-annex]; an appendix can contain any necessary supplementary material, while an evidence annex is specifically organized as a reviewable evidence package.

##### checklist_strength
B — Institutionally recognized, with format controlled by the target publisher, contract, agency, or recipient.

#### Token: [bibliography]
##### taxon
Section Tokens → Supporting Structures → Consolidated cited-source register

##### aliases
Reference list, works cited, literature cited

##### use_when
Use this when readers need complete publication information for sources cited or consulted under the governing style. You need every entry to resolve to a real source and correspond correctly with in-text references.

##### implicit_checklist
- Include every cited source required by the style.
- Remove uncited entries unless a bibliography permits consulted works.
- Verify authors, title, publication, date, identifier, and pages.
- Apply one citation style consistently.
- Distinguish versions, editions, preprints, and final publications.
- Preserve stable links or persistent identifiers where allowed.
- Reconcile in-text citations and entries.

##### description_cues
- “List every source so readers can locate it.”
- “Fix missing and duplicate references.”
- “Use one citation style consistently.”
- “Check that every in-text citation has an entry.”

##### boundary
Not [citation-audit]; a bibliography is the source register itself, while a citation audit examines whether citation use and metadata are correct.

##### checklist_strength
A — Defined by the target publisher, court, agency, style manual, or submission standard.

#### Token: [glossary]
##### taxon
Section Tokens → Supporting Structures → Controlled term-definition reference

##### aliases
Terminology glossary, definitions list

##### use_when
Use this when specialized, overloaded, invented, or regulated terms must retain one meaning throughout the document. You need definitions that control interpretation rather than restating common dictionary meanings.

##### implicit_checklist
- Select terms whose meaning affects interpretation.
- Define each term precisely and noncircularly.
- Distinguish near-neighbor terms.
- Align definitions with standards and body usage.
- Identify abbreviations and prohibited synonyms where necessary.
- Update definitions when terminology changes.
- Resolve conflicts with contractual or statutory definitions.

##### description_cues
- “Define the terms readers could interpret differently.”
- “Keep one meaning for each technical word.”
- “Separate similar concepts that people keep confusing.”
- “Make the definitions control the rest of the document.”

##### boundary
Not [acronym-list]; a glossary defines concepts and controlled meanings, while an acronym list expands shortened forms.

##### checklist_strength
A — Defined when statutory, contractual, or standard terminology governs; otherwise B.

#### Token: [cross-reference-system]
##### taxon
Section Tokens → Supporting Structures → Internal navigation and dependency network

##### aliases
Internal reference scheme, document cross-referencing

##### use_when
Use this when sections, figures, tables, requirements, appendices, or related documents depend on one another. You need stable references that survive revision and direct readers to the exact supporting location.

##### implicit_checklist
- Assign unique labels to referenced objects.
- Use automated or controlled references where possible.
- Point to exact sections, tables, figures, or requirements.
- Prevent circular and broken references.
- Update references after reordering or renumbering.
- Distinguish internal from external document references.
- Verify every reference before release.

##### description_cues
- “Let readers jump to the exact supporting section.”
- “Stop section numbers from breaking after edits.”
- “Connect requirements to figures and appendices.”
- “Find references that point nowhere.”

##### boundary
Not [cross-reference-integrity]; the cross-reference system is the document’s navigation design, while cross-reference integrity is the production check proving that system remains correct.

##### checklist_strength
B — Institutionally recognized, with conventions controlled by the authoring system, standard, or document-control process.

#### Token: [acronym-list]
##### taxon
Section Tokens → Supporting Structures → Abbreviation expansion register

##### aliases
List of abbreviations, abbreviations index

##### use_when
Use this when the document contains enough abbreviations that readers cannot reliably retain or decode them. You need one authoritative expansion for every retained acronym.

##### implicit_checklist
- Inventory acronyms used in the document.
- Expand each acronym accurately.
- Remove unused or duplicate entries.
- Resolve acronyms with multiple meanings.
- Match capitalization and punctuation to body usage.
- Define acronyms at first use unless the governing standard says otherwise.
- Exclude abbreviations that add no efficiency.

##### description_cues
- “Give readers one place to decode the abbreviations.”
- “Find acronyms that were never defined.”
- “Resolve abbreviations that mean two different things.”
- “Remove shorthand that appears only once.”

##### boundary
Not [glossary]; an acronym list expands shortened forms, while a glossary defines substantive concepts and controlled meanings.

##### checklist_strength
B — Institutionally recognized, with requirements controlled by the named publisher, agency, contract, or style guide.

#### Token: [evidence-annex]
##### taxon
Section Tokens → Supporting Structures → Structured verification evidence package

##### aliases
Evidence appendix, substantiation annex, audit evidence pack

##### use_when
Use this when reviewers need direct access to the records, calculations, exhibits, extracts, or test outputs supporting material claims. You need evidence organized by claim or criterion rather than stored as an undifferentiated attachment pile.

##### implicit_checklist
- Index evidence by claim, requirement, or finding.
- Preserve source, date, owner, and integrity metadata.
- Include only material and authorized evidence.
- Explain transformations, excerpts, and redactions.
- Maintain stable exhibit identifiers.
- Reference each exhibit from the body.
- Distinguish primary evidence from summaries.
- Protect confidential, privileged, or controlled content.

##### description_cues
- “Put the proof behind each finding in one reviewable package.”
- “Let auditors inspect the source records directly.”
- “Organize exhibits by the claim they support.”
- “Record what was redacted and why.”

##### boundary
Not [appendix]; an evidence annex is organized specifically to substantiate claims or compliance, while an appendix can serve any supplementary function.

##### checklist_strength
A — Defined when a regulator, court, auditor, contract, or assurance process specifies evidence requirements; otherwise B.

## Class: Voice and Register
> Tokens governing rhetorical stance, authority, and tonal calibration

### Subclass: Technical Register
> Precision, jargon calibration, domain vocabulary, hedging discipline

#### Token: [terminology-control]
##### taxon
Voice and Register → Technical Register → Stable domain-term governance

##### aliases
Controlled terminology, term discipline

##### use_when
Use this when multiple authors, disciplines, or source documents use different words for the same thing or the same word for different things. You need a stable vocabulary that prevents semantic drift.

##### implicit_checklist
- Select preferred terms.
- Define ambiguous and specialized terms.
- Record prohibited or deprecated synonyms.
- Distinguish near-neighbor concepts.
- Apply terms consistently across text, figures, and tables.
- Reconcile terminology with governing standards.
- Audit revisions for drift.

##### description_cues
- “Use one name for the same component everywhere.”
- “Stop switching between similar technical terms.”
- “Define words that have different meanings across teams.”
- “Align the vocabulary with the governing standard.”

##### boundary
Not [jargon-calibration]; terminology control stabilizes meaning, while jargon calibration decides how much specialized vocabulary the audience can absorb.

##### checklist_strength
B — Institutionally recognized, with preferred terms controlled by the named domain, standard, contract, or organization.

#### Token: [jargon-calibration]
##### taxon
Voice and Register → Technical Register → Audience-matched specialist vocabulary density

##### aliases
Technical vocabulary calibration, jargon level

##### use_when
Use this when the document must remain technically exact without becoming inaccessible to its intended readers. You need to retain terms that carry real precision and explain or replace terms that only exclude the audience.

##### implicit_checklist
- Identify the audience’s domain knowledge.
- Retain terms with unique technical meaning.
- Define unavoidable specialized language.
- Replace ornamental or organization-specific shorthand.
- Stage terminology from familiar to specialized.
- Test whether simplification changes technical meaning.
- Maintain consistency after explanations.

##### description_cues
- “Keep it accurate for experts but readable to nonexperts.”
- “Explain the terms the committee will not know.”
- “Remove insider shorthand that adds no precision.”
- “Do not simplify away the technical distinction.”

##### boundary
Not [terminology-control]; jargon calibration manages audience accessibility, while terminology control governs semantic consistency.

##### checklist_strength
C — Practitioner-dependent; name the reader’s expertise, decision role, and tolerance for technical detail.

#### Token: [precision-register]
##### taxon
Voice and Register → Technical Register → Quantified and operationally exact expression

##### aliases
Exact technical register, specification register

##### use_when
Use this when vague language would create design, test, legal, or operational ambiguity. You need measurable quantities, defined subjects, explicit conditions, and observable actions.

##### implicit_checklist
- Replace vague quantities with values, ranges, or thresholds.
- Name the actor, object, and action.
- State conditions, units, and reference frames.
- Distinguish requirement from preference.
- Remove ambiguous pronouns and modifiers.
- Use defined terms consistently.
- Expose uncertainty instead of concealing it with vague wording.

##### description_cues
- “Replace ‘fast,’ ‘large,’ and ‘adequate’ with measurable terms.”
- “Say who performs the action.”
- “Include units and operating conditions.”
- “Write so two engineers cannot interpret it differently.”

##### boundary
Not [measurement-language]; precision register governs exact expression broadly, while measurement language governs how quantities, uncertainty, and comparisons are reported.

##### checklist_strength
A — Defined when a specification, contract, regulatory rule, or technical standard governs wording; otherwise B.

#### Token: [hedging-discipline]
##### taxon
Voice and Register → Technical Register → Controlled uncertainty language

##### aliases
Qualification discipline, uncertainty wording discipline

##### use_when
Use this when the document contains uncertain, probabilistic, preliminary, or inference-based conclusions. You need qualifiers that accurately encode evidence strength without evasiveness or automatic softening.

##### implicit_checklist
- Identify claims requiring qualification.
- Match hedge strength to evidence.
- Remove unsupported certainty.
- Remove habitual qualifiers where evidence is decisive.
- Place qualifiers beside the affected proposition.
- Use defined confidence language where available.
- Maintain consistent treatment across summaries and body text.

##### description_cues
- “Stop saying ‘may’ in every sentence.”
- “Use caution only where the evidence requires it.”
- “Do not state preliminary evidence as fact.”
- “Make certainty language consistent.”

##### boundary
Not [confidence-calibration]; hedging discipline controls linguistic qualifiers, while confidence calibration defines the underlying evidentiary certainty scale.

##### checklist_strength
C — Practitioner-dependent unless a named regulatory, intelligence, or scientific framework defines required terminology.

#### Token: [definition-first-register]
##### taxon
Voice and Register → Technical Register → Term-before-use explanatory stance

##### aliases
Definition-led register, explicit-definition style

##### use_when
Use this when the argument depends on specialized distinctions that readers cannot safely infer from context. You need concepts defined before they carry argumentative weight.

##### implicit_checklist
- Identify terms that control later reasoning.
- Define terms before substantive use.
- Distinguish the term from near neighbors.
- Use examples or counterexamples where needed.
- Preserve the definition across sections.
- Avoid redefining terms opportunistically.

##### description_cues
- “Define the concept before building arguments on it.”
- “Do not assume the reader knows this distinction.”
- “Give a counterexample so the boundary is clear.”
- “Use the same meaning after the definition.”

##### boundary
Not [glossary]; definition-first register governs when and how terms are introduced in narrative, while a glossary is a consolidated reference section.

##### checklist_strength
C — Practitioner-dependent; name the audience and concepts whose interpretation controls the decision.

#### Token: [measurement-language]
##### taxon
Voice and Register → Technical Register → Quantitative evidence reporting register

##### aliases
Quantitative reporting language, metrological language

##### use_when
Use this when the document reports measured, estimated, modeled, or compared quantities. You need values tied to units, uncertainty, conditions, resolution, and reference baselines.

##### implicit_checklist
- State units and measurement conditions.
- Distinguish measured, estimated, and modeled values.
- Report uncertainty, confidence intervals, or tolerances.
- Use significant figures consistent with measurement capability.
- Define denominators, baselines, and percentage changes.
- Separate detection limit from zero.
- Identify calibration, method, and data source where material.

##### description_cues
- “Report the number with its uncertainty.”
- “Say whether this was measured or modeled.”
- “Define what the percentage is relative to.”
- “Do not imply more precision than the instrument supports.”

##### boundary
Not [precision-register]; measurement language specifically governs quantitative reporting, while precision register governs exact technical expression across all statement types.

##### checklist_strength
A — Defined by metrology, statistical, laboratory, engineering, or regulatory reporting standards.

### Subclass: Authority Register
> Confidence display, credibility signals, institutional framing

#### Token: [institutional-voice]
##### taxon
Voice and Register → Authority Register → Organization-attributed formal stance

##### aliases
Organizational voice, official institutional register

##### use_when
Use this when the document speaks on behalf of an organization rather than an individual author. You need claims, commitments, permissions, and limitations aligned with institutional authority.

##### implicit_checklist
- Identify the speaking institution.
- Use approved names, titles, and policy terminology.
- Distinguish institutional position from author opinion.
- Avoid commitments beyond delegated authority.
- Align statements with approved policy and records.
- Apply required legal, regulatory, and brand language.
- Record approval and ownership.

##### description_cues
- “Write this as the organization’s official position.”
- “Do not make promises the author cannot authorize.”
- “Use the institution’s approved terminology.”
- “Separate official policy from personal interpretation.”

##### boundary
Not [normative-voice]; institutional voice identifies who is speaking, while normative voice states binding obligations or permissions.

##### checklist_strength
B — Institutionally recognized, with language controlled by the named organization, policy owner, and approval chain.

#### Token: [expert-witness-voice]
##### taxon
Voice and Register → Authority Register → Qualified independent technical opinion

##### aliases
Expert-report register, forensic expert voice

##### use_when
Use this when a qualified specialist must explain methods, facts, opinions, and limitations for a court, tribunal, insurer, or formal investigation. You need independence, methodological transparency, and clear separation between observed fact and expert opinion.

##### implicit_checklist
- State qualifications and scope of instruction.
- Identify materials reviewed.
- Separate facts, assumptions, analysis, and opinions.
- Explain methods and governing standards.
- Address alternative explanations.
- State limitations and degree of certainty.
- Avoid advocacy beyond the expert role.
- Include required declarations and duties.

##### description_cues
- “Write this so a court can distinguish fact from expert opinion.”
- “Explain the technical reasoning without becoming an advocate.”
- “State qualifications, materials, methods, and limitations.”
- “Address the strongest competing explanation.”

##### boundary
Not [evidentiary-voice]; expert-witness voice is tied to a qualified person’s independent opinion, while evidentiary voice can present support without invoking expert status.

##### checklist_strength
A — Defined by the governing court, tribunal, procedural rules, jurisdiction, and expert-witness duties.

#### Token: [normative-voice]
##### taxon
Voice and Register → Authority Register → Obligation and permission register

##### aliases
Requirements voice, prescriptive register

##### use_when
Use this when the document defines what is required, permitted, prohibited, or optional. You need consistent normative verbs tied to an identified authority and subject.

##### implicit_checklist
- Define the authority issuing obligations.
- Use controlled verbs for requirement, permission, and recommendation.
- Identify the responsible actor.
- State conditions and exceptions.
- Avoid mixing descriptive and normative statements.
- Make requirements testable.
- Resolve conflicts and precedence.

##### description_cues
- “State what must happen and what is optional.”
- “Use one word for binding requirements.”
- “Name who is responsible for compliance.”
- “Do not hide obligations inside descriptive prose.”

##### boundary
Not [institutional-voice]; normative voice governs obligation strength, while institutional voice governs the identity and authority of the speaker.

##### checklist_strength
A — Defined by the named standard, contract, regulation, policy, or specification convention.

#### Token: [advisory-voice]
##### taxon
Voice and Register → Authority Register → Nonbinding expert guidance stance

##### aliases
Guidance register, consultative voice

##### use_when
Use this when the document provides informed recommendations without issuing binding requirements. You need readers to distinguish guidance, rationale, options, and conditions from mandatory obligations.

##### implicit_checklist
- Identify the advisor and intended recipient.
- State the recommendation and rationale.
- Distinguish advice from requirement.
- Present alternatives and tradeoffs.
- Identify assumptions and conditions.
- State decision ownership.
- Avoid implying authority the writer does not possess.

##### description_cues
- “Recommend a course without pretending it is mandatory.”
- “Explain why the advice applies.”
- “Leave the final decision with the authorized reader.”
- “Separate guidance from policy.”

##### boundary
Not [normative-voice]; advisory voice recommends, while normative voice imposes or records binding obligations and permissions.

##### checklist_strength
C — Practitioner-dependent; name the advisor, recipient, decision, and authority boundary.

#### Token: [evidentiary-voice]
##### taxon
Voice and Register → Authority Register → Source-grounded factual presentation stance

##### aliases
Evidence-led voice, substantiated register

##### use_when
Use this when credibility must come from transparent evidence rather than status, confidence, or rhetoric. You need factual statements linked to sources, methods, and uncertainty.

##### implicit_checklist
- Distinguish observed fact from inference.
- Cite material source-dependent statements.
- Describe evidence quality and limitations.
- Avoid unsupported intensifiers.
- Present contrary evidence where material.
- Preserve traceability to records.
- Match conclusion strength to support.

##### description_cues
- “Let the evidence carry the authority.”
- “Show where every important fact came from.”
- “Separate what was observed from what was inferred.”
- “Do not use confident tone to replace proof.”

##### boundary
Not [expert-witness-voice]; evidentiary voice relies on transparent support, while expert-witness voice also invokes a qualified individual’s formal opinion and duties.

##### checklist_strength
B — Institutionally recognized, with evidence expectations controlled by the named reviewer, auditor, regulator, or court.

#### Token: [accountability-voice]
##### taxon
Voice and Register → Authority Register → Ownership-explicit commitment stance

##### aliases
Ownership register, accountable action voice

##### use_when
Use this when the document assigns actions, decisions, failures, commitments, or follow-up to identifiable roles. You need active constructions that make ownership and timing inspectable.

##### implicit_checklist
- Name the responsible role or party.
- State the action or commitment.
- Define due date or trigger.
- Identify approval and escalation authority.
- Record dependencies and required evidence.
- Avoid passive constructions that erase responsibility.
- Distinguish owner from contributor or reviewer.

##### description_cues
- “Say who owns the action.”
- “Replace ‘will be reviewed’ with the responsible role.”
- “Add a deadline and closure evidence.”
- “Do not let responsibility disappear into passive voice.”

##### boundary
Not [institutional-voice]; accountability voice makes ownership explicit, while institutional voice establishes the organization speaking.

##### checklist_strength
B — Institutionally recognized, with ownership fields controlled by the named governance, quality, project, or corrective-action process.

### Subclass: Reviewer Register
> Reviewer-model alignment, committee awareness, objection anticipation

#### Token: [reviewer-alignment]
##### taxon
Voice and Register → Reviewer Register → Evaluator-matched presentation strategy

##### aliases
Audience alignment, review alignment

##### use_when
Use this when the same evidence must be presented differently for a regulator, scientist, executive, engineer, or investor. You need terminology, ordering, density, and emphasis matched to the reviewer’s actual decision.

##### implicit_checklist
- Identify reviewer role and authority.
- Map formal criteria and likely concerns.
- Select evidence depth and order.
- Use familiar terminology without sacrificing accuracy.
- Surface decision-driving information early.
- Anticipate objections and required proof.
- Preserve the same underlying facts across versions.

##### description_cues
- “Write this for the people who will judge it.”
- “Put their decision criteria first.”
- “Use the level of detail this panel can evaluate.”
- “Do not change facts when changing audience.”

##### boundary
Not [reviewer-model]; reviewer alignment is the applied rhetorical strategy, while the reviewer model is the explicit representation of the evaluator.

##### checklist_strength
C — Practitioner-dependent; name the reviewer, decision, criteria, and time available.

#### Token: [committee-register]
##### taxon
Voice and Register → Reviewer Register → Multi-stakeholder deliberative stance

##### aliases
Panel register, board-committee voice

##### use_when
Use this when a group with different specialties and incentives must reach a collective decision. You need shared definitions, explicit tradeoffs, visible dissent, and a clear decision surface.

##### implicit_checklist
- Identify committee mandate and membership.
- Separate common facts from specialist detail.
- Define shared decision criteria.
- Surface cross-functional tradeoffs.
- Record material dissent and unresolved issues.
- State the requested collective decision.
- Avoid writing solely for the loudest specialist.

##### description_cues
- “Write for a group that must decide together.”
- “Give specialists enough detail without losing everyone else.”
- “Make disagreements and tradeoffs visible.”
- “End with a decision the committee can record.”

##### boundary
Not [reviewer-alignment]; committee register specifically addresses collective deliberation across multiple reviewer roles, while reviewer alignment can target one evaluator type.

##### checklist_strength
B — Institutionally recognized, with form controlled by the named board, committee, panel, or governance charter.

#### Token: [skeptical-review-register]
##### taxon
Voice and Register → Reviewer Register → Adversarially robust explanatory stance

##### aliases
Critical-review register, skeptical-reader voice

##### use_when
Use this when reviewers are expected to challenge assumptions, sources, methods, and favorable interpretations. You need direct evidence, explicit uncertainty, and fair treatment of counterarguments.

##### implicit_checklist
- State material assumptions.
- Present source and method limitations.
- Address strongest counterarguments.
- Avoid promotional or self-validating language.
- Distinguish evidence from interpretation.
- Show sensitivity to alternative inputs.
- State what would falsify the conclusion.

##### description_cues
- “Assume the reader is trying to disprove the case.”
- “Show the weak points before the reviewer finds them.”
- “State what evidence would change the conclusion.”
- “Remove sales language and unsupported confidence.”

##### boundary
Not [technical-review-register]; skeptical-review register emphasizes adversarial challenge, while technical-review register emphasizes engineering completeness and correctness.

##### checklist_strength
C — Practitioner-dependent; name the skeptical audience, disputed claim, and evidence standard.

#### Token: [technical-review-register]
##### taxon
Voice and Register → Reviewer Register → Engineering-review evaluation stance

##### aliases
Engineering review voice, design-review register

##### use_when
Use this when engineers or technical authorities must inspect correctness, interfaces, assumptions, calculations, and verification readiness. You need precise configuration, traceability, and unresolved technical risk made prominent.

##### implicit_checklist
- Identify configuration and design baseline.
- Trace claims to requirements, analyses, and tests.
- Expose assumptions, interfaces, and dependencies.
- Present calculations and evidence at reviewable depth.
- Separate open items from closed evidence.
- Classify technical risk and maturity.
- State required dispositions and owners.

##### description_cues
- “Write this for engineers reviewing the design.”
- “Show the exact configuration and requirement trace.”
- “Expose calculations, interfaces, and open risks.”
- “Make review actions easy to assign.”

##### boundary
Not [regulatory-review-register]; technical-review register centers on engineering adequacy, while regulatory-review register centers on statutory compliance and agency decision standards.

##### checklist_strength
B — Institutionally recognized, with expectations controlled by the named technical authority, lifecycle review, and engineering standard.

#### Token: [funding-panel-register]
##### taxon
Voice and Register → Reviewer Register → Competitive grant-review stance

##### aliases
Grant-panel register, peer-review funding voice

##### use_when
Use this when reviewers must rank a proposal against competing applications under published criteria. You need significance, feasibility, differentiation, team capability, and impact made easy to score.

##### implicit_checklist
- Map content to each review criterion.
- State the problem and impact early.
- Distinguish the proposal from funded and published work.
- Make feasibility evidence and risks visible.
- Align aims, approach, budget, and team.
- Anticipate score-driving weaknesses.
- Use headings and signposts matching the solicitation.

##### description_cues
- “Write so reviewers can score every criterion.”
- “Make the impact and feasibility obvious.”
- “Show why this proposal should outrank alternatives.”
- “Address the weaknesses that lower grant scores.”

##### boundary
Not [committee-register]; funding-panel register is optimized for competitive grant scoring, while committee register supports broader collective deliberation.

##### checklist_strength
A — Defined by the named funding opportunity, agency review criteria, and panel instructions.

#### Token: [regulatory-review-register]
##### taxon
Voice and Register → Reviewer Register → Compliance-and-evidence agency stance

##### aliases
Agency review register, regulatory submission voice

##### use_when
Use this when a regulator must determine whether statutory and evidentiary requirements have been met. You need claims organized around legal criteria, traceable evidence, deviations, risk, and formal responses.

##### implicit_checklist
- Map sections to regulatory requirements.
- Use defined statutory and technical terminology.
- Distinguish required evidence from supplemental argument.
- State deviations, gaps, and justifications.
- Maintain consistency across forms, modules, and labeling.
- Anticipate agency questions.
- Avoid promotional statements unsupported by the dossier.

##### description_cues
- “Write this for an agency reviewer.”
- “Organize the evidence around the controlling rule.”
- “Make every compliance statement traceable.”
- “Address gaps before the regulator asks.”

##### boundary
Not [technical-review-register]; regulatory-review register is governed by legal and agency criteria, while technical-review register is governed by engineering adequacy and lifecycle maturity.

##### checklist_strength
A — Defined by the named regulator, statute, regulation, guidance, and submission pathway.

## Class: Document Production
> Tokens governing assembly, revision, provenance, and handoff

### Subclass: Assembly
> Section ordering, internal consistency, cross-reference integrity, versioning

#### Token: [section-architecture]
##### taxon
Document Production → Assembly → Functional document sequence design

##### aliases
Document architecture, section plan, structural outline

##### use_when
Use this when the document contains the right material but lacks an order that supports understanding or decision. You need every section assigned a distinct function and placed according to reader dependency.

##### implicit_checklist
- Identify the document’s governing outcome.
- Assign one function to each major section.
- Order sections by reader information needs.
- Place evidence before dependent conclusions.
- Remove duplicate and orphan sections.
- Align headings with genre expectations.
- Test the sequence against reviewer workflow.

##### description_cues
- “Put the sections in the order readers need them.”
- “Stop repeating the same content in several places.”
- “Give each section one job.”
- “Make the structure support the final decision.”

##### boundary
Not [narrative-thread]; section architecture defines the structural sequence, while narrative thread maintains continuity of meaning across that sequence.

##### checklist_strength
B — Institutionally recognized, with structure controlled by the genre, template, reviewer, or submission standard.

#### Token: [internal-consistency-check]
##### taxon
Document Production → Assembly → Contradiction and alignment inspection

##### aliases
Consistency review, document reconciliation

##### use_when
Use this when values, names, dates, requirements, claims, or conclusions appear in multiple locations. You need to detect contradictions and resolve them against an authoritative source.

##### implicit_checklist
- Compare repeated facts, names, dates, and values.
- Reconcile summaries with body evidence.
- Match tables, figures, and narrative.
- Verify terminology and defined terms.
- Check requirement, claim, and recommendation status.
- Identify the authoritative source for conflicts.
- Record unresolved discrepancies.

##### description_cues
- “Find places where the document contradicts itself.”
- “Make the executive summary match the detailed results.”
- “Check that names, dates, and numbers agree everywhere.”
- “Resolve conflicts against one source of truth.”

##### boundary
Not [citation-audit]; internal consistency checks agreement within the document, while citation audit checks correspondence with external sources and references.

##### checklist_strength
B — Institutionally recognized, with conflict authority determined by the document-control and source-of-truth rules.

#### Token: [cross-reference-integrity]
##### taxon
Document Production → Assembly → Verified internal-link correctness

##### aliases
Reference integrity, internal link validation

##### use_when
Use this when edits, renumbering, or document merging can break references to sections, figures, tables, requirements, or appendices. You need every reference to resolve to the intended current object.

##### implicit_checklist
- Resolve every internal reference.
- Detect missing, duplicate, and stale labels.
- Confirm referenced content matches the surrounding claim.
- Update references after structural changes.
- Verify hyperlinks and bookmarks.
- Check references across document-set boundaries.
- Record intentionally unresolved placeholders.

##### description_cues
- “Find references that point to the wrong section.”
- “Fix broken figure and table numbers.”
- “Check links after rearranging the document.”
- “Verify that every ‘see below’ still makes sense.”

##### boundary
Not [cross-reference-system]; cross-reference integrity is the production verification, while the cross-reference system is the designed navigation scheme.

##### checklist_strength
B — Institutionally recognized, with acceptance controlled by the publication, contract, or document-release process.

#### Token: [version-control-block]
##### taxon
Document Production → Assembly → Document identity and revision record

##### aliases
Revision block, document-control block, version history

##### use_when
Use this when readers must know which document version is current, what changed, who approved it, and which configuration it governs. You need version identity embedded in the released artifact.

##### implicit_checklist
- Assign document identifier and revision.
- Record title, owner, status, and effective date.
- Summarize revision changes.
- Identify authors, reviewers, and approvers.
- State superseded versions.
- Link the version to configuration or release baseline.
- Prevent uncontrolled copies from appearing current.

##### description_cues
- “Show which revision this is.”
- “Record who approved the change.”
- “Identify what this version supersedes.”
- “Tie the document to the correct system baseline.”

##### boundary
Not [prompt-provenance-manifest]; a version-control block records document revision identity, while a provenance manifest traces broader source, transformation, and generation history.

##### checklist_strength
A — Defined when a quality, regulatory, defense, or configuration-management standard controls document revisions; otherwise B.

#### Token: [document-set-manifest]
##### taxon
Document Production → Assembly → Deliverable-set inventory and identity map

##### aliases
Document manifest, deliverables index, package inventory

##### use_when
Use this when a release contains multiple files whose completeness and relationships must be verified. You need one authoritative inventory of required items, versions, checksums, status, and dependencies.

##### implicit_checklist
- List every required file and document.
- Record identifier, revision, date, owner, and status.
- Include filenames, formats, sizes, and checksums where appropriate.
- Map dependencies and supersession.
- Identify missing, optional, and excluded items.
- Reconcile the manifest with the actual package.
- Sign or approve the final inventory.

##### description_cues
- “List everything that belongs in the delivery.”
- “Prove no file is missing or from the wrong revision.”
- “Record checksums and package contents.”
- “Show how the documents relate to one another.”

##### boundary
Not [submission-package]; a document-set manifest inventories the package, while a submission package includes the complete files, forms, evidence, and transmission artifacts.

##### checklist_strength
B — Institutionally recognized, with required fields controlled by the recipient, configuration system, or delivery contract.

#### Token: [narrative-thread]
##### taxon
Document Production → Assembly → Cross-section continuity of question and answer

##### aliases
Argument thread, through-line, narrative continuity

##### use_when
Use this when each section is individually competent but the document feels fragmented. You need the problem, governing claim, evidence, and decision to remain connected across transitions.

##### implicit_checklist
- State the governing question or proposition.
- Connect each section to that question.
- Use transitions that explain logical movement.
- Maintain terminology and actors.
- Reintroduce context after long technical detours.
- Remove sections that do not advance the document.
- Reconcile opening promises with closing answers.

##### description_cues
- “Make the document feel like one argument.”
- “Explain why each section follows the previous one.”
- “Stop the report from reading like pasted fragments.”
- “Carry the same question from opening to conclusion.”

##### boundary
Not [section-architecture]; narrative thread creates continuity across sections, while section architecture defines the sections and their order.

##### checklist_strength
C — Practitioner-dependent; name the governing question, audience, and decision path.

### Subclass: Revision
> Revision scope, targeted vs. structural revision, revision round management

#### Token: [structural-revision]
##### taxon
Document Production → Revision → Architecture-level reorganization

##### aliases
Developmental restructuring, macro revision

##### use_when
Use this when the document’s order, argument, genre fit, section function, or evidence placement is fundamentally wrong. You need to change architecture before polishing sentences.

##### implicit_checklist
- Reconfirm audience, genre, and outcome.
- Diagnose failures in section function and order.
- Rebuild the claim and evidence hierarchy.
- Move, merge, split, add, or delete sections.
- Preserve authoritative content and trace changes.
- Reconcile summaries and references after restructuring.
- Defer sentence-level polish until architecture stabilizes.

##### description_cues
- “The pieces are here, but the document is built wrong.”
- “Reorganize the whole argument.”
- “Move evidence to the sections where it belongs.”
- “Fix the structure before editing wording.”

##### boundary
Not [targeted-revision]; structural revision changes the document’s architecture, while targeted revision changes a bounded passage, issue, or criterion.

##### checklist_strength
C — Practitioner-dependent; name the genre, audience, and structural defect.

#### Token: [targeted-revision]
##### taxon
Document Production → Revision → Bounded issue correction

##### aliases
Focused revision, local revision

##### use_when
Use this when a defined section, claim, reviewer comment, inconsistency, or defect must be corrected without reopening the whole document. You need the change contained and its downstream effects checked.

##### implicit_checklist
- Define the exact revision target.
- Identify controlling comment, evidence, or requirement.
- Modify only affected content.
- Check dependent claims, references, and summaries.
- Preserve unrelated approved language.
- Record the change and resolution.
- Verify that the defect is closed.

##### description_cues
- “Fix this one section without rewriting everything.”
- “Address the reviewer’s specific comment.”
- “Change the affected claim and all places that depend on it.”
- “Preserve approved material outside the scope.”

##### boundary
Not [structural-revision]; targeted revision repairs a bounded defect, while structural revision changes the document’s organizing architecture.

##### checklist_strength
B — Institutionally recognized when governed by a formal review comment, change request, or controlled revision process.

#### Token: [substantive-edit]
##### taxon
Document Production → Revision → Meaning and argument correction

##### aliases
Content edit, substantive revision

##### use_when
Use this when sentences are readable but claims, evidence, logic, completeness, or technical accuracy need correction. You need to alter meaning where required while preserving supported content.

##### implicit_checklist
- Verify factual and technical accuracy.
- Repair unsupported or overstated claims.
- Add missing evidence and reasoning.
- Resolve contradictions and ambiguity.
- Improve section purpose and argument flow.
- Preserve author intent where evidence supports it.
- Flag questions requiring subject-matter authority.

##### description_cues
- “Fix the actual reasoning, not just grammar.”
- “Correct unsupported conclusions.”
- “Add missing technical explanation.”
- “Resolve contradictions and factual errors.”

##### boundary
Not [copyedit-pass]; substantive editing changes meaning and argument, while copyediting corrects language and style without materially changing content.

##### checklist_strength
C — Practitioner-dependent; name the technical authority, audience, and permissible degree of meaning change.

#### Token: [copyedit-pass]
##### taxon
Document Production → Revision → Language and style conformance pass

##### aliases
Copyediting, line edit, mechanical edit

##### use_when
Use this after content and structure are stable and the document needs grammar, usage, consistency, and style correction. You need sentence-level improvement without silently changing technical or legal meaning.

##### implicit_checklist
- Correct grammar, punctuation, spelling, and syntax.
- Apply the governing style guide.
- Standardize capitalization, numerals, abbreviations, and units.
- Remove accidental repetition and ambiguity.
- Preserve defined terms and normative strength.
- Query changes that alter meaning.
- Recheck references, tables, and captions after edits.

##### description_cues
- “Polish the language after the content is approved.”
- “Apply the style guide consistently.”
- “Fix grammar without changing technical meaning.”
- “Standardize numbers, units, and capitalization.”

##### boundary
Not [substantive-edit]; copyediting improves language and consistency, while substantive editing changes claims, evidence, and reasoning.

##### checklist_strength
A — Defined by the named publisher, agency, organization, or style manual.

#### Token: [revision-round]
##### taxon
Document Production → Revision → Controlled review-and-change cycle

##### aliases
Review cycle, revision cycle, comment round

##### use_when
Use this when multiple reviewers submit changes and the document must progress through identifiable stages. You need one baseline, one comment set, clear dispositions, and an approved output for each round.

##### implicit_checklist
- Freeze the input baseline.
- Identify reviewers, scope, and deadline.
- Consolidate duplicate and conflicting comments.
- Assign owners and dispositions.
- Track accepted, rejected, deferred, and queried changes.
- Produce a new controlled version.
- Close the round with approval and unresolved-item record.

##### description_cues
- “Manage this as the next review cycle.”
- “Combine comments from several reviewers.”
- “Record which changes were accepted or rejected.”
- “Produce one approved version at the end of the round.”

##### boundary
Not [change-response-matrix]; a revision round is the complete review cycle, while a change-response matrix is the artifact used to track individual comments and dispositions.

##### checklist_strength
B — Institutionally recognized, with stages controlled by the named review, publication, regulatory, or configuration process.

#### Token: [change-response-matrix]
##### taxon
Document Production → Revision → Comment-to-disposition trace table

##### aliases
Response-to-comments table, comment resolution matrix, review disposition log

##### use_when
Use this when reviewers need proof that every comment was considered and resolved. You need each comment, source, response, document change, owner, and status recorded.

##### implicit_checklist
- Assign an identifier to every comment.
- Preserve reviewer wording and location.
- Record interpretation of the requested change.
- State accept, reject, partial, defer, or clarify disposition.
- Explain rationale.
- Link to the revised location and version.
- Identify owner and closure status.
- Obtain reviewer acceptance where required.

##### description_cues
- “Show how every reviewer comment was handled.”
- “Link each response to the exact document change.”
- “Explain why a requested change was rejected.”
- “Keep unresolved comments visible.”

##### boundary
Not [revision-round]; a change-response matrix tracks individual comments, while a revision round governs the whole review cycle and resulting baseline.

##### checklist_strength
A — Defined when a regulator, standards body, design review, or formal approval process requires traceable comment resolution; otherwise B.

### Subclass: Provenance and Citation
> Citation audit, source traceability, reference verification, prior art search

#### Token: [citation-audit]
##### taxon
Document Production → Provenance and Citation → Citation correctness and placement inspection

##### aliases
Reference audit, citation check

##### use_when
Use this when the document contains source-dependent statements and you need to verify that citations are present, accurate, properly placed, and stylistically compliant. You need more than a formatted bibliography.

##### implicit_checklist
- Identify statements requiring citation.
- Verify that cited sources support the exact claim.
- Check citation placement and scope.
- Reconcile in-text citations with the bibliography.
- Detect duplicate, missing, and orphan references.
- Apply the governing citation style.
- Flag overreliance on secondary or low-quality sources.

##### description_cues
- “Check whether every sourced claim has the right citation.”
- “Verify that the source actually says what the text claims.”
- “Find missing and unused references.”
- “Fix citations that are attached to the wrong sentence.”

##### boundary
Not [reference-verification]; citation audit examines citation use throughout the document, while reference verification validates source identity and bibliographic metadata.

##### checklist_strength
A — Defined by the named publisher, court, agency, style guide, or academic-integrity standard.

#### Token: [source-traceability]
##### taxon
Document Production → Provenance and Citation → Claim-to-origin reconstruction

##### aliases
Source lineage, evidence traceability, origin trace

##### use_when
Use this when readers or maintainers must reconstruct where a fact, figure, quotation, requirement, or conclusion originated. You need persistent links between document content and authoritative source material.

##### implicit_checklist
- Assign stable source identifiers.
- Link claims, values, and figures to source locations.
- Record source version, date, and access context.
- Preserve transformation and extraction notes.
- Distinguish primary, secondary, and derivative sources.
- Track source substitutions and supersession.
- Identify content with no recoverable origin.

##### description_cues
- “Show where this number came from.”
- “Trace the requirement back to the controlling document.”
- “Record which version of the source was used.”
- “Let another reviewer reproduce the source path.”

##### boundary
Not [evidence-provenance]; source traceability links document content to origins, while evidence provenance additionally records custody, transformation, and integrity history.

##### checklist_strength
B — Institutionally recognized, with required depth controlled by the named audit, regulatory, engineering, or scholarly process.

#### Token: [reference-verification]
##### taxon
Document Production → Provenance and Citation → Source identity and metadata validation

##### aliases
Bibliographic verification, source validation

##### use_when
Use this when references have been imported, copied, generated, or assembled from inconsistent records. You need to prove that each cited source exists and that its author, title, date, publication, identifier, and version are correct.

##### implicit_checklist
- Resolve each reference to an authoritative record.
- Verify authors, title, venue, date, volume, issue, and pages.
- Confirm DOI, accession, patent, case, report, or standard number.
- Distinguish preprint, accepted manuscript, and final version.
- Repair broken or misleading links.
- Detect fabricated, conflated, and duplicate sources.
- Record inaccessible or unverifiable references.

##### description_cues
- “Check that every cited source is real.”
- “Verify the DOI, title, authors, and date.”
- “Replace the preprint with the final article where appropriate.”
- “Find references created from bad metadata.”

##### boundary
Not [citation-audit]; reference verification validates the source record itself, while citation audit validates how that source is used in the document.

##### checklist_strength
A — Defined by the target citation standard, publisher, court, regulator, or evidence policy.

#### Token: [prior-art-search]
##### taxon
Document Production → Provenance and Citation → Patent-relevant disclosure retrieval process

##### aliases
Patent search, novelty search, patentability search

##### use_when
Use this when you need to locate earlier patents, publications, products, or public disclosures relevant to an invention. You need a documented search strategy and result set, not only a few similar patents.

##### implicit_checklist
- Define invention concepts and searchable elements.
- Develop keywords, synonyms, classifications, assignees, and citations.
- Search patent and nonpatent literature.
- Record databases, jurisdictions, dates, and queries.
- Follow backward and forward citations.
- Screen results against claim concepts.
- Preserve search limitations and update date.
- Separate search findings from legal conclusions.

##### description_cues
- “Find what existed before this invention.”
- “Search patents and publications using multiple terms.”
- “Record exactly how the search was performed.”
- “Follow related classifications and citations.”

##### boundary
Not [prior-art-analysis]; prior-art search retrieves and records candidate disclosures, while prior-art analysis compares those disclosures against invention or claim elements.

##### checklist_strength
A — Defined by patentability objectives, jurisdictional prior-art rules, and professional search practice.

#### Token: [evidence-provenance]
##### taxon
Document Production → Provenance and Citation → Evidence origin, custody, and transformation record

##### aliases
Evidence lineage, data provenance, provenance record

##### use_when
Use this when evidence has been collected, transferred, cleaned, transformed, summarized, or analyzed before entering the document. You need the history required to assess authenticity and reproduce derived results.

##### implicit_checklist
- Identify origin, creator, collection time, and method.
- Record custody, storage, transfer, and access.
- Document cleaning, redaction, transformation, and analysis.
- Preserve versions, hashes, and integrity checks.
- Link derived artifacts to source evidence.
- Identify missing provenance and unverifiable steps.
- Apply retention and confidentiality controls.

##### description_cues
- “Show the full history of this evidence.”
- “Record who collected it and how it was changed.”
- “Link the chart back to the original data.”
- “Prove that the evidence remained intact.”

##### boundary
Not [source-traceability]; evidence provenance records origin, custody, and transformation history, while source traceability primarily links document content to source locations.

##### checklist_strength
A — Defined when legal, forensic, laboratory, clinical, regulated, or quality-system provenance rules apply; otherwise B.

#### Token: [citation-completeness]
##### taxon
Document Production → Provenance and Citation → Coverage of source-dependent content

##### aliases
Reference coverage, citation coverage

##### use_when
Use this when the document appears well referenced but may contain uncited facts, borrowed concepts, data, methods, quotations, or disputed propositions. You need complete coverage without citing common knowledge or the author’s own analysis unnecessarily.

##### implicit_checklist
- Identify externally sourced factual statements.
- Cite quotations, data, methods, definitions, and nonobvious claims.
- Distinguish common knowledge from source-dependent content.
- Add citations at the point of dependence.
- Detect paragraphs supported only by one distant citation.
- Remove citations that do not support any statement.
- Apply field-specific expectations for primary sources.

##### description_cues
- “Find facts that still need a source.”
- “Check whether borrowed methods and definitions are credited.”
- “Do not leave one citation to cover an entire page of claims.”
- “Avoid citing things that are purely our own analysis.”

##### boundary
Not [citation-function]; citation completeness checks whether all source-dependent content is supported, while citation function identifies the rhetorical role of each citation.

##### checklist_strength
A — Defined by the target publisher, academic-integrity rule, court, regulator, or evidence standard.

### Subclass: Handoff
> Submission package completeness, delivery format, document set integrity

#### Token: [submission-package]
##### taxon
Document Production → Handoff → Complete recipient-ready filing set

##### aliases
Submission set, filing package, delivery package

##### use_when
Use this when a document must cross into a journal, agency, court, customer, board, or procurement system with all required companions. You need the complete set validated against the recipient’s intake rules.

##### implicit_checklist
- Inventory the primary document and required attachments.
- Include forms, declarations, metadata, exhibits, and supporting files.
- Apply naming, format, size, and packaging rules.
- Verify signatures, approvals, and dates.
- Remove drafts, hidden comments, and uncontrolled files.
- Run portal or recipient validation.
- Preserve the submitted snapshot and receipt.
- Record omissions, waivers, and follow-up items.

##### description_cues
- “Prepare everything needed for the actual submission.”
- “Include the forms and attachments, not only the main document.”
- “Validate the files before uploading.”
- “Save proof of exactly what was sent.”

##### boundary
Not [document-set-manifest]; a submission package is the complete deliverable set, while a manifest inventories its contents.

##### checklist_strength
A — Defined by the named recipient, portal, solicitation, court, publisher, contract, or regulator.

#### Token: [delivery-format-profile]
##### taxon
Document Production → Handoff → Recipient-specific file and rendering requirements

##### aliases
Output profile, delivery specification, format requirements

##### use_when
Use this when the same document can be technically complete yet rejected because of file type, size, rendering, accessibility, metadata, or packaging. You need a controlled target profile for final generation and validation.

##### implicit_checklist
- Identify accepted file types and versions.
- Apply page, size, resolution, font-embedding, and color rules.
- Preserve searchable text and required accessibility.
- Set metadata, bookmarks, tags, and security options.
- Validate links, media, forms, and attachments.
- Test rendering in the recipient environment.
- Record conversion tools and final checksums.

##### description_cues
- “Deliver this in exactly the format the recipient accepts.”
- “Prevent the PDF from breaking after upload.”
- “Meet file size, accessibility, and metadata rules.”
- “Validate the final rendered artifact.”

##### boundary
Not [submission-package]; a delivery format profile defines technical file requirements, while a submission package contains all required substantive and administrative items.

##### checklist_strength
A — Defined by the named recipient, portal, publisher, regulator, court, or contract.

#### Token: [document-set-integrity]
##### taxon
Document Production → Handoff → Cross-file coherence and completeness verification

##### aliases
Package integrity, deliverable-set consistency

##### use_when
Use this when multiple documents, spreadsheets, drawings, exhibits, or attachments must function as one coherent release. You need their identities, references, values, statuses, and dependencies reconciled.

##### implicit_checklist
- Reconcile package contents with the manifest.
- Verify identifiers, revisions, dates, and configuration.
- Check values and claims repeated across files.
- Resolve cross-document references.
- Detect missing, duplicate, superseded, and unauthorized files.
- Validate signatures, approvals, and access controls.
- Confirm package extraction and opening.
- Preserve checksums and release evidence.

##### description_cues
- “Make the whole delivery agree with itself.”
- “Check that every referenced attachment is present.”
- “Remove old revisions from the package.”
- “Prove the files arrived intact and open correctly.”

##### boundary
Not [internal-consistency-check]; document-set integrity applies across the complete released package, while internal consistency check applies primarily within one document.

##### checklist_strength
B — Institutionally recognized, with acceptance controlled by the named recipient, configuration system, or contract.

#### Token: [signoff-routing]
##### taxon
Document Production → Handoff → Ordered review and authorization path

##### aliases
Approval routing, signature workflow, review routing

##### use_when
Use this when a document cannot be released until designated reviewers and authorities have approved it in the required order. You need role, sequence, status, delegation, and evidence controlled.

##### implicit_checklist
- Identify required reviewers and approvers.
- Define review sequence and parallel paths.
- State scope of each approval.
- Track status, comments, dates, and signatures.
- Handle delegation, absence, and rejected approval.
- Prevent release before mandatory signoff.
- Preserve the approval record with the final version.

##### description_cues
- “Send this through the correct approval chain.”
- “Do not release it until every required person signs.”
- “Show which reviewer is blocking the document.”
- “Keep the signatures tied to the exact final version.”

##### boundary
Not [revision-round]; signoff routing governs authorization to release, while a revision round governs review comments and document changes.

##### checklist_strength
A — Defined when a quality, legal, regulatory, contractual, or configuration process prescribes approval roles; otherwise B.

#### Token: [transmittal-letter]
##### taxon
Document Production → Handoff → Formal delivery context and action notice

##### aliases
Cover letter, letter of transmittal, submission cover note

##### use_when
Use this when a recipient needs a formal record of what is being delivered, under which authority, for what purpose, and what response is requested. You need the delivery context without duplicating the substantive document.

##### implicit_checklist
- Identify sender, recipient, date, and authority.
- List transmitted items and revisions.
- State purpose and requested action.
- Reference contract, docket, solicitation, or prior correspondence.
- Identify confidentiality, handling, and response requirements.
- Note exceptions, substitutions, or missing items.
- Provide contact and acknowledgment instructions.

##### description_cues
- “Formally tell the recipient what is enclosed.”
- “State why the package is being sent.”
- “Ask for acknowledgment, approval, or review.”
- “Record any exception in the delivery.”

##### boundary
Not [executive-summary]; a transmittal letter frames the act of delivery, while an executive summary condenses the document’s substantive findings and recommendation.

##### checklist_strength
B — Institutionally recognized, with form controlled by the recipient, contract, court, agency, or organizational correspondence standard.

#### Token: [release-manifest]
##### taxon
Document Production → Handoff → Final authorized release record

##### aliases
Release record, publication manifest, issued-document register

##### use_when
Use this when a document or package must be issued as an official controlled release. You need a record of exact artifacts, versions, approvals, destinations, restrictions, and release time.

##### implicit_checklist
- Assign release identifier and timestamp.
- List released artifacts, revisions, and checksums.
- Record approvals and release authority.
- Identify recipients, destinations, and distribution restrictions.
- State superseded releases and effectivity.
- Link known deviations, waivers, and residual issues.
- Preserve retrieval and rollback information.
- Confirm archival and retention status.

##### description_cues
- “Record exactly what was officially released.”
- “Tie the issued files to approvals and recipients.”
- “Identify what this release supersedes.”
- “Preserve enough information to retrieve or roll it back.”

##### boundary
Not [document-set-manifest]; a release manifest records the authorized issuance event, while a document-set manifest inventories the package independent of release authority.

##### checklist_strength
A — Defined when a configuration, quality, regulatory, publication, or contractual release process governs issuance.
