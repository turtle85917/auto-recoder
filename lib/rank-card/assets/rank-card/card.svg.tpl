<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="560" height="242" viewBox="0 0 560 242" role="img" aria-labelledby="title">
  <title id="title">$handle · $rank · $rating $delta_label · $solved solved · Class $level · $streak days · $updated</title>
  <defs>
    <clipPath id="bounds"><rect width="560" height="242" rx="14"/></clipPath>
    <linearGradient id="shade">
      <stop stop-color="$base"/><stop offset=".19" stop-color="$base" stop-opacity=".90"/>
      <stop offset=".30" stop-color="$base" stop-opacity=".76"/><stop offset=".59" stop-color="$base" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="progress"><stop stop-color="$start"/><stop offset="1" stop-color="$accent"/></linearGradient>
  </defs>
  <g clip-path="url(#bounds)" font-family="Segoe UI,Arial,sans-serif" fill="#fff">
    <rect width="560" height="242" fill="$base"/>
    <image width="560" height="148" preserveAspectRatio="none" xlink:href="data:image/png;base64,$landscape"/>
    <rect width="560" height="148" fill="url(#shade)"/>
    <image x="26" y="42" width="51" height="60" xlink:href="data:image/svg+xml;base64,$badge"/>
    <g font-family="Consolas,Liberation Mono,monospace" font-weight="700">
      <text x="92" y="68" font-size="$size" letter-spacing="-.8">$handle</text>
      <text x="92" y="94" font-size="15" fill="$accent" letter-spacing="1.65">$rank</text>
    </g>
    <g font-size="13" fill="#c6c6d9">
      <text x="28" y="166">Rating</text><text x="219" y="166">Solved</text>
      <text x="345" y="166">Class</text><text x="441" y="166">Streak</text>
    </g>
    <g font-size="17" font-weight="700" letter-spacing="-.3">
      <text x="73" y="166">$rating<tspan dx="7" font-size="13" fill="$delta_color" letter-spacing="0">$delta</tspan></text>
      <text x="267" y="166">$solved</text><text x="387" y="166">$level</text>
      <text x="532" y="166" text-anchor="end">$streak_label</text>
    </g>
    <rect x="28" y="191" width="504" height="7" rx="3.5" fill="#ffffff" fill-opacity=".14"/>
    <rect x="28" y="191" width="$bar_width" height="7" rx="3.5" fill="url(#progress)"/>
    <g font-size="13" font-weight="600">
      <text x="28" y="218" fill="$accent">$percent%</text>
      <path d="M72 207v13" stroke="#ffffff" stroke-opacity=".22"/>
      <text x="84" y="218">$points<tspan fill="#c8cbda" font-weight="400">$to</tspan><tspan fill="$next_color">$next_name</tspan></text>
    </g>
    <text x="532" y="218" text-anchor="end" font-size="12" fill="#b2b4c7">Updated $updated</text>
  </g>
</svg>
