#!/usr/bin/env bash
# Lets GitHub publish the website to Firebase Hosting. Mario runs it once, in the Google Cloud Shell.
# handoff/website.md has the steps.
#
# It makes no password and no key, so there is nothing that could leak. GitHub proves with every run who it is
# (Google calls this Workload Identity Federation), and Google lets it in only if
#   - it is the repository onyxtide/nemwer, by its number, which nobody else can ever get,
#   - on the branch main,
#   - in the workflow "Website", which publishes only after all its tests have passed.
# What it may then do: publish to Hosting, and look up the settings of the project. It can change nothing else.
#
# You can run it again at any time. What is there already is kept.
# To take the permission back: gcloud iam workload-identity-pools delete github --location=global --project=nemwer
set -euo pipefail
export CLOUDSDK_CORE_DISABLE_PROMPTS=1

PROJECT=nemwer
NUMBER=909161158699
REPOSITORY=1507763527
WORKFLOW=onyxtide/nemwer/.github/workflows/web.yml@refs/heads/main

ACCOUNT=website-publisher
EMAIL=$ACCOUNT@$PROJECT.iam.gserviceaccount.com
POOL=github
PROVIDER=website
POOL_NAME=projects/$NUMBER/locations/global/workloadIdentityPools/$POOL
IN_POOL=(--workload-identity-pool="$POOL" --location=global --project="$PROJECT")

# What was switched on or made a moment ago is not known everywhere at Google yet, so a refusal is not the last word.
again() {
  for _ in 1 2 3 4 5; do
    if "$@"; then return 0; fi
    sleep "${NEMWER_WAIT:-12}"
  done
  return 1
}
there() { "$@" >/dev/null 2>&1; }

main() {
  echo '1 of 4  Switch on what is needed'
  if ! gcloud services enable iam.googleapis.com iamcredentials.googleapis.com sts.googleapis.com \
    cloudresourcemanager.googleapis.com serviceusage.googleapis.com firebasehosting.googleapis.com --project="$PROJECT"; then
    echo "Nothing was changed. Are you signed in with the Google account that owns the Firebase project $PROJECT?" >&2
    return 1
  fi

  echo '2 of 4  An account that may only publish the website'
  if ! there gcloud iam service-accounts describe "$EMAIL" --project="$PROJECT"; then
    again gcloud iam service-accounts create "$ACCOUNT" --project="$PROJECT" --display-name='Publishes the website from GitHub'
  fi
  # The first is for publishing. The Firebase tools need the other two to look up the project.
  for role in roles/firebasehosting.admin roles/serviceusage.apiKeysViewer roles/serviceusage.serviceUsageConsumer; do
    again gcloud projects add-iam-policy-binding "$PROJECT" --member="serviceAccount:$EMAIL" --role="$role" --condition=None --format=none
  done

  echo '3 of 4  Trust GitHub, but only this repository, this branch and this workflow'
  if ! there gcloud iam workload-identity-pools describe "$POOL" --location=global --project="$PROJECT"; then
    again gcloud iam workload-identity-pools create "$POOL" --location=global --project="$PROJECT" --display-name=GitHub
  fi
  does=create-oidc
  if there gcloud iam workload-identity-pools providers describe "$PROVIDER" "${IN_POOL[@]}"; then does=update-oidc; fi
  again gcloud iam workload-identity-pools providers "$does" "$PROVIDER" "${IN_POOL[@]}" \
    --issuer-uri=https://token.actions.githubusercontent.com \
    --attribute-mapping=google.subject=assertion.sub,attribute.repository_id=assertion.repository_id \
    --attribute-condition="assertion.repository_id == '$REPOSITORY' && assertion.ref == 'refs/heads/main' && assertion.workflow_ref == '$WORKFLOW'"

  echo '4 of 4  Let the two work together'
  again gcloud iam service-accounts add-iam-policy-binding "$EMAIL" --project="$PROJECT" --role=roles/iam.workloadIdentityUser \
    --member="principalSet://iam.googleapis.com/$POOL_NAME/attribute.repository_id/$REPOSITORY" --condition=None --format=none

  echo
  echo 'Done. From now on the website is published after every merge into main. The workflow uses:'
  echo "  $POOL_NAME/providers/$PROVIDER"
  echo "  $EMAIL"
}

# Whoever pipes this file into bash has the rest of it waiting where a program looks for typed answers.
main </dev/null
