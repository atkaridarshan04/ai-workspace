"""atkaridarshan-org repos. chart-release is not used in any repo."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import *

# 1 platform-gitops-template
p = P('two-clusters', 'Two clusters share only Git and the image registry', 'GitHub Actions builds and signs one image and stores it in Amazon ECR, in the AWS account of prod. Kargo, in the non-prod cluster, finds the new image. For dev and staging it commits the version to Git. For prod it opens a pull request that a person merges. Each cluster has its own Argo CD, which reads Git and changes only its own cluster. Both clusters run the same image. Kargo has no access to the prod cluster.')
p.box(16, 296, 584, 440); p.box(760, 296, 324, 440)
p.text(34, 718, 'Non-prod cluster', 'z tb', 'start'); p.text(778, 718, 'Prod cluster', 'z to', 'start')
p.node(110, 150, 'actions.svg', 'GitHub Actions', 'builds and signs', 1)
p.node(330, 150, 'ecr.png', 'Amazon ECR', "in prod's account", 2)
p.node(330, 400, 'kargo.png', 'Kargo', 'finds new versions', 3)
p.node(680, 150, 'github.svg', 'Git', 'what should run', 4)
p.node(330, 600, 'argo.svg', 'Argo CD', 'changes only this cluster', 5)
p.node(920, 400, 'argo.svg', 'Argo CD', 'changes only this cluster', 5)
p.card(110, 600, 150, 72, 'dev, staging'); p.card(920, 600, 150, 72, 'prod')
p.line('M152 150H283', 'g'); p.line('M330 248V353', 'g')
p.line('M372 385H640V259', 'b'); p.line('M372 420H668V259', 'o')
p.text(488, 372, 'commits: dev, staging', 'tb'); p.text(488, 446, 'pull request: prod', 'to'); p.text(488, 469, 'you merge it')
p.line('M696 248V600H377', 'k'); p.line('M722 150H920V353', 'k')
p.line('M288 600H192', 'b'); p.line('M920 498V557', 'o')
p.line('M280 248V272H110V557', 'k', True); p.line('M330 108V84H1050V600H1002', 'k', True); p.text(900, 112, 'the same image runs in both')
p.run(('g', 'M152 150H330')); p.run(('g', 'M330 248V400')); p.run(('b', 'M372 385H640V252')); p.run(('k', 'M696 248V600H330')); p.run(('b', 'M288 600H185'))
p.run(('o', 'M372 420H668V252')); p.run(('k', 'M722 150H920V400')); p.run(('o', 'M920 498V564')); p.save(752)

# 2 software-templates
p = P('new-service', 'A new service: the portal prepares it, people switch it on', 'One form in the portal creates a new repo with code, CI and docs, opens a pull request on infra-live for the image repository, opens a pull request on platform-gitops that runs the service in dev, and adds the service to the catalog. The first CI run fails, because the image has no place to go yet. Then people do three steps in order: platform-team merges the infra-live pull request and applies it with Terraform, someone runs the failed CI job again, and someone merges the deployment pull request. Argo CD then starts the service in dev.')
C = (370, 650, 930)
p.box(16, 66, 1068, 290, 'The portal, from one form'); p.box(16, 404, 1068, 200, 'People, in this order', 'tg')
p.node(110, 190, 'backstage.svg', 'Backstage', 'you fill in a form')
for x, i, t, u in zip(C, ('terraform.svg', 'github.svg', 'argo.svg'), ('Pull request', 'New repo', 'Pull request'), ('to infra-live, adds|a place for the image', 'code, CI and docs', 'to platform-gitops,|runs it in dev')): p.node(x, 190, i, t, u)
p.line('M152 190H230V118H930V143', 'b')
for x in C[:2]: p.line(f'M{x} 118V143', 'b')
p.text(650, 310, 'The first CI run fails:', 'tr'); p.text(650, 333, 'no place for the image yet', 'tr')
p.text(110, 310, 'Also adds it'); p.text(110, 333, 'to the catalog')
for i, (x, t, u, v) in enumerate(zip(C, ('Merge and apply', 'Run CI again', 'Merge'), ('platform-team does this,', 'now the image is signed', 'Argo CD starts the'), ('with Terraform', 'and stored', 'service in dev'))):
    p.card(x, 510, 236, 112, t, u, v, c='cg', n=i+1); p.line(f'M{x} {346 if i == 1 else 306}V447', 'k')
    if i: p.line(f'M{x-162} 510H{x-125}', 'g')
p.text(110, 494, 'After that,'); p.text(110, 517, 'every merge to main'); p.text(110, 540, 'reaches dev by itself')
p.run(*(('b', f'M152 190H230V118H{x}V190') for x in C))
for i, x in enumerate(C):
    p.run(('k', f'M{x} {346 if i == 1 else 306}V510'))
    if i < 2: p.run(('g', f'M{x+118} 510H{x+162}'))
p.save(620)

# 3 ci-workflows
p = P('version-last', 'The version comes last, so it always means a signed image', 'The shared workflow builds the image and pushes it without a version. Trivy scans it. If it has a critical vulnerability with a fix, the run stops and the image never gets a version, so nothing deploys it. Otherwise Syft lists its contents, cosign signs the image, the list and the record of how it was built, and only then the image gets its version. Kargo looks for versions only.')
X = (110, 330, 550, 770, 990)
for i, (x, k, t, u) in enumerate(zip(X, ('actions.svg', 'trivy.svg', 'list', 'cosign.svg', 'ecr.png'), ('Build', 'Trivy', 'Syft', 'cosign', 'Version'), ('pushed, no version yet', 'looks for known holes', 'lists the contents', 'signs image and list', 'main-1a2b3c4 or 1.2.3'))):
    p.node(x, 138, k, t, u, i+1)
    if i: p.line(f'M{x-178} 138H{x-47}', 'g')
p.line('M330 236V330', 'r'); p.text(346, 278, 'a critical hole that has a fix', 'tr', 'start'); p.text(346, 301, 'stops the run', 'tr', 'start')
p.card(330, 380, 360, 88, 'Image without a version', 'nothing deploys it', c='cr')
p.line('M990 236V327', 'g'); p.node(990, 374, 'kargo.png', 'Kargo', 'finds versions only')
p.run(('g', 'M110 138H330')); p.run(('r', 'M330 236V340')); p.run(('g', 'M330 138H550')); p.run(('g', 'M550 138H770')); p.run(('g', 'M770 138H990')); p.run(('g', 'M990 236V374')); p.save(490)

# 4 helm-charts
p = P('canary-check', 'One of four pods tries the new version, and its logs decide', 'With canary.enabled and four replicas, the new version first replaces one of the four pods and gets about a quarter of the requests. Its request logs go to Loki. Argo Rollouts checks them three times, a minute apart: at least 95 percent without a server error, and 95 percent answered within 500 milliseconds. No data counts as a failure. If every check passes, the other pods follow one at a time. If one fails, the new pod is removed and the old version stays.')
p.box(16, 66, 336, 330, 'A release starts')
p.text(184, 130, 'all requests')
for i in range(4):
    x = 36 + i*76; block(p, x, 200, 68, 'fb' if i == 3 else 'f1', 'v2' if i == 3 else 'v1'); p.line(f'M{x+34} 146V193', 'b' if i == 3 else 'k')
p.text(146, 288, 'three old pods'); p.text(298, 288, 'one new', 'tb')
p.text(184, 344, 'The new pod gets about'); p.text(184, 367, 'a quarter of the requests')
p.node(450, 227, 'loki.png', 'Loki', 'request logs')
p.line('M336 227H403', 'b'); p.line('M492 227H545', 'b')
p.card(680, 227, 256, 190, 'Argo Rollouts', '3 checks, a minute apart:', '95% without server errors', '95% within 500 ms', 'no data means failed', c='cb')
p.box(866, 66, 218, 176, 'All pass', 'tg'); p.box(866, 266, 218, 176, 'One fails', 'tr')
for i in range(4): block(p, 884 + i*46, 112, 42, 'f2', 'v2'); block(p, 884 + i*46, 312, 42, 'f1', 'v1')
p.text(975, 198, 'the other pods follow,'); p.text(975, 221, 'one at a time'); p.text(975, 398, 'the new pod goes,'); p.text(975, 421, 'the old version stays')
p.line('M808 160H859', 'g'); p.line('M808 294H859', 'r')
p.text(550, 430, 'Few users? A test job can send requests during the check.')
p.run(*(('b' if i == 3 else 'k', f'M{70+i*76} 146V220') for i in range(4))); p.run(('b', 'M336 227H450')); p.run(('b', 'M492 227H560')); p.run(('g', 'M808 160H870')); p.run(('r', 'M808 294H870')); p.save(458)

# 5 terraform-aws-platform, modules/irsa-role
p = P('irsa', 'One service account gets AWS access, and no key is stored', 'A pod that runs as the service account orders in the namespace orders shows AWS a token signed by the cluster. The IAM role accepts only that namespace and service account, and AWS returns credentials that expire soon. With them the pod calls AWS, as far as the policy of the role allows. A pod with another service account is refused.')
p.box(16, 66, 330, 380, 'EKS cluster', 'tb'); p.box(606, 66, 478, 380, 'AWS', 'to')
p.card(181, 226, 270, 100, 'orders pod', 'namespace: orders', 'service account: orders', c='cg'); p.card(181, 376, 270, 84, 'Any other pod', 'another service account', c='cr')
p.card(740, 290, 224, 256, 'IAM role', 'accepts only', 'namespace: orders', 'service account: orders'); p.card(978, 226, 172, 100, 'AWS service', "within the role's", 'policy')
p.line('M316 208H621', 'b'); p.line('M628 244H323', 'g'); p.line('M316 376H621', 'r')
p.text(476, 194, '1  token from the cluster', 'tb'); p.text(476, 270, '2  short-lived credentials', 'tg'); p.text(476, 362, 'token for another name', 'tr'); p.text(476, 402, 'refused', 'tr')
p.line('M181 176V122H978V169', 'o'); p.text(476, 108, '3  calls AWS', 'to')
p.run(('b', 'M316 208H640')); p.run(('g', 'M628 244H300')); p.run(('o', 'M181 176V122H978V190')); p.run(('r', 'M316 376H640')); p.save(462)

# 6 helm-charts: how a chart release travels
p = P('chart-release', 'One chart release moves through dev, staging and prod', 'You merge a new version in Chart.yaml. GitHub Actions publishes the chart and creates the release tag, for example service-1.5.0. Kargo finds the tag and moves it to dev by itself. Once dev is healthy it moves the same release to staging by itself. For prod it opens a pull request, and merging that deploys the release that staging ran.')
X = (140, 413, 687, 960)
for i, (x, k, t, u) in enumerate(zip(X, ('github.svg', 'actions.svg', 'helm.svg', 'kargo.png'), ('You merge', 'GitHub Actions', 'Release tag', 'Kargo'), ('a new version in Chart.yaml', 'publishes the chart', 'service-1.5.0', 'finds the new tag'))):
    p.node(x, 138, k, t, u, i+1)
    if i: p.line(f'M{X[i-1]+42} 138H{x-47}', 'g')
p.box(16, 296, 1068, 170); p.text(164, 325, 'Kargo moves the same release', 'z m', 'start')
E4 = (('dev', 'by itself', '', 'cb'), ('staging', 'by itself,', 'once dev is healthy', 'cb'), ('Pull request', 'you merge it', '', 'co2 cp'), ('prod', 'the chart', 'that staging ran', 'cg'))
for i, (x, (t, u, v, c)) in enumerate(zip(X, E4)):
    p.card(x, 394, 208, 96, t, *[q for q in (u, v) if q], c=c.split()[-1])
    if i: p.line(f'M{X[i-1]+104} 394H{x-111}', 'b' if i == 1 else 'p' if i == 2 else 'g')
p.line('M960 236V268H140V339', 'b')
p.run(('g', 'M140 138H960')); p.run(('b', 'M960 236V268H140V394')); p.run(('b', 'M140 394H413')); p.run(('p', 'M413 394H687')); p.run(('g', 'M687 394H960')); p.save(482)
