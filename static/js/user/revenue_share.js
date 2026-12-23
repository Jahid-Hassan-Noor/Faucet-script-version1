const claimButton = document.getElementById("claim_button");
const shareTokens = document.getElementById("share_tokens");
const shareAvailable = document.getElementById("share_available");
const shareNotAvailable = document.getElementById("share_not_available");
const dontHaveShare = document.getElementById("dont_have_share");
const sharesCount = document.getElementById("shares_count");
const shareAmountToBuy = document.getElementById("share_amount");
const sharePrice = document.getElementById("share_price");
const clcSharePrice = document.getElementById("calculated_share_price");
const sharesCountContent = sharesCount.textContent;
const shareAmount = shareTokens.textContent;
const sharePriceContent = sharePrice.textContent;
const sharesCountInt = parseInt(sharesCountContent)
const amountInt = parseInt(shareAmount)
const sharePriceInt = parseInt(sharePriceContent)
shareTokens.style.display = "none";
sharePrice.style.display = "none";


if ( sharesCountInt > 0 ) {

  if ( amountInt > 0 ) {
    claimButton.style.display = "flex";
    claimButton.disabled = false;
    shareAvailable.style.display = "flex";
    shareNotAvailable.style.display = "none";
    dontHaveShare.style.display = "none";
  } else {
    claimButton.style.display = "none";
    claimButton.disabled = true;
    shareAvailable.style.display = "none";
    shareNotAvailable.style.display = "flex";
    dontHaveShare.style.display = "none";
  }
} else {
  claimButton.style.display = "none";
  claimButton.disabled = true;
  shareAvailable.style.display = "none";
  shareNotAvailable.style.display = "none";
  dontHaveShare.style.display = "flex";
}



setInterval(() => {
  
  const shareAmountToBuyContent = shareAmountToBuy.value;
  const shareAmountToBuyInt = parseInt(shareAmountToBuyContent)

  const totalPrice = shareAmountToBuyInt * sharePriceInt
  clcSharePrice.value = totalPrice

}, 1000);

if (window.history.replaceState) {
  window.history.replaceState(null, null, window.location.href);
}