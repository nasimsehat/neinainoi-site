"""Writes the private preview pages from data.json. Run: python3 app/build.py

Every page is static HTML, so the site and the index work without JavaScript.
app.js adds the bag, filters and switchers; field.js is the builder.
"""
import html
import json
import pathlib

HERE = pathlib.Path(__file__).parent
DATA = json.loads((HERE / 'data.json').read_text())
WORDMARK = (HERE / 'wordmark.svg').read_text().strip()
e = html.escape

# The three parts, measured from the founder's final drawing (Rhino screenshot, 29 Nov 2026):
# outlines in units of w (one limb width), origin at the foot centre, y up is negative.
# Checked against the drawing: 95% of its outline within 0.05 w of these. The PDF replaces them.
PARTS = {
    'nei': 'M-0.5 0H0.5V-9H-0.5Z',
    'nai': 'M-2.17 0C-2.170 -0.065 -2.169 -0.299 -2.169 -0.390C-2.169 -0.481 -2.169 -0.494 -2.169 -0.545C-2.169 -0.597 -2.170 -0.649 -2.169 -0.701C-2.168 -0.753 -2.163 -0.805 -2.162 -0.857C-2.161 -0.909 -2.165 -0.961 -2.162 -1.013C-2.160 -1.065 -2.155 -1.117 -2.149 -1.169C-2.144 -1.221 -2.134 -1.273 -2.130 -1.325C-2.126 -1.377 -2.126 -1.429 -2.123 -1.481C-2.121 -1.532 -2.122 -1.584 -2.117 -1.636C-2.111 -1.688 -2.100 -1.740 -2.091 -1.792C-2.082 -1.844 -2.069 -1.896 -2.065 -1.948C-2.061 -2.000 -2.073 -2.052 -2.065 -2.104C-2.057 -2.156 -2.029 -2.208 -2.019 -2.260C-2.010 -2.312 -2.016 -2.364 -2.006 -2.416C-1.997 -2.468 -1.976 -2.519 -1.961 -2.571C-1.946 -2.623 -1.929 -2.675 -1.916 -2.727C-1.903 -2.779 -1.895 -2.831 -1.883 -2.883C-1.871 -2.935 -1.858 -2.987 -1.844 -3.039C-1.830 -3.091 -1.816 -3.143 -1.799 -3.195C-1.781 -3.247 -1.760 -3.299 -1.740 -3.351C-1.721 -3.403 -1.696 -3.472 -1.682 -3.506C-1.668 -3.541 -1.663 -3.541 -1.656 -3.558C-1.648 -3.576 -1.646 -3.593 -1.636 -3.610C-1.627 -3.628 -1.604 -3.645 -1.597 -3.662C-1.591 -3.680 -1.604 -3.697 -1.597 -3.714C-1.591 -3.732 -1.570 -3.749 -1.558 -3.766C-1.547 -3.784 -1.537 -3.801 -1.526 -3.818C-1.515 -3.835 -1.502 -3.853 -1.494 -3.870C-1.485 -3.887 -1.482 -3.905 -1.474 -3.922C-1.466 -3.939 -1.458 -3.957 -1.448 -3.974C-1.438 -3.991 -1.425 -4.009 -1.416 -4.026C-1.406 -4.043 -1.399 -4.061 -1.390 -4.078C-1.380 -4.095 -1.369 -4.113 -1.357 -4.130C-1.345 -4.147 -1.330 -4.165 -1.318 -4.182C-1.306 -4.199 -1.299 -4.216 -1.286 -4.234C-1.273 -4.251 -1.253 -4.268 -1.240 -4.286C-1.227 -4.303 -1.222 -4.320 -1.208 -4.338C-1.194 -4.355 -1.172 -4.372 -1.156 -4.390C-1.140 -4.407 -1.126 -4.424 -1.110 -4.442C-1.095 -4.459 -1.082 -4.476 -1.065 -4.494C-1.048 -4.511 -1.026 -4.528 -1.006 -4.545C-0.987 -4.563 -0.970 -4.580 -0.948 -4.597C-0.926 -4.615 -0.899 -4.632 -0.877 -4.649C-0.854 -4.667 -0.835 -4.684 -0.812 -4.701C-0.788 -4.719 -0.763 -4.736 -0.734 -4.753C-0.705 -4.771 -0.668 -4.788 -0.636 -4.805C-0.605 -4.823 -0.652 -4.825 -0.545 -4.857C-0.439 -4.890 -0.091 -4.976 0.000 -5.000C0.091 -4.976 0.439 -4.890 0.545 -4.857C0.652 -4.825 0.605 -4.823 0.636 -4.805C0.668 -4.788 0.705 -4.771 0.734 -4.753C0.763 -4.736 0.788 -4.719 0.812 -4.701C0.835 -4.684 0.854 -4.667 0.877 -4.649C0.899 -4.632 0.926 -4.615 0.948 -4.597C0.970 -4.580 0.987 -4.563 1.006 -4.545C1.026 -4.528 1.048 -4.511 1.065 -4.494C1.082 -4.476 1.095 -4.459 1.110 -4.442C1.126 -4.424 1.140 -4.407 1.156 -4.390C1.172 -4.372 1.194 -4.355 1.208 -4.338C1.222 -4.320 1.227 -4.303 1.240 -4.286C1.253 -4.268 1.273 -4.251 1.286 -4.234C1.299 -4.216 1.306 -4.199 1.318 -4.182C1.330 -4.165 1.345 -4.147 1.357 -4.130C1.369 -4.113 1.380 -4.095 1.390 -4.078C1.399 -4.061 1.406 -4.043 1.416 -4.026C1.425 -4.009 1.438 -3.991 1.448 -3.974C1.458 -3.957 1.466 -3.939 1.474 -3.922C1.482 -3.905 1.485 -3.887 1.494 -3.870C1.502 -3.853 1.515 -3.835 1.526 -3.818C1.537 -3.801 1.547 -3.784 1.558 -3.766C1.570 -3.749 1.591 -3.732 1.597 -3.714C1.604 -3.697 1.591 -3.680 1.597 -3.662C1.604 -3.645 1.627 -3.628 1.636 -3.610C1.646 -3.593 1.648 -3.576 1.656 -3.558C1.663 -3.541 1.668 -3.541 1.682 -3.506C1.696 -3.472 1.721 -3.403 1.740 -3.351C1.760 -3.299 1.781 -3.247 1.799 -3.195C1.816 -3.143 1.830 -3.091 1.844 -3.039C1.858 -2.987 1.871 -2.935 1.883 -2.883C1.895 -2.831 1.903 -2.779 1.916 -2.727C1.929 -2.675 1.946 -2.623 1.961 -2.571C1.976 -2.519 1.997 -2.468 2.006 -2.416C2.016 -2.364 2.010 -2.312 2.019 -2.260C2.029 -2.208 2.057 -2.156 2.065 -2.104C2.073 -2.052 2.061 -2.000 2.065 -1.948C2.069 -1.896 2.082 -1.844 2.091 -1.792C2.100 -1.740 2.111 -1.688 2.117 -1.636C2.122 -1.584 2.121 -1.532 2.123 -1.481C2.126 -1.429 2.126 -1.377 2.130 -1.325C2.134 -1.273 2.144 -1.221 2.149 -1.169C2.155 -1.117 2.160 -1.065 2.162 -1.013C2.165 -0.961 2.161 -0.909 2.162 -0.857C2.163 -0.805 2.168 -0.753 2.169 -0.701C2.170 -0.649 2.169 -0.597 2.169 -0.545C2.169 -0.494 2.169 -0.481 2.169 -0.390C2.169 -0.299 2.170 -0.065 2.170 0.000H1.17C1.171 -0.065 1.173 -0.299 1.175 -0.390C1.177 -0.481 1.182 -0.494 1.182 -0.545C1.182 -0.597 1.177 -0.649 1.175 -0.701C1.173 -0.753 1.172 -0.805 1.169 -0.857C1.166 -0.909 1.162 -0.961 1.156 -1.013C1.149 -1.065 1.134 -1.117 1.130 -1.169C1.126 -1.221 1.130 -1.273 1.130 -1.325C1.130 -1.377 1.133 -1.429 1.130 -1.481C1.127 -1.532 1.120 -1.584 1.110 -1.636C1.101 -1.688 1.077 -1.740 1.071 -1.792C1.066 -1.844 1.085 -1.896 1.078 -1.948C1.070 -2.000 1.036 -2.052 1.026 -2.104C1.016 -2.156 1.029 -2.208 1.019 -2.260C1.010 -2.312 0.981 -2.364 0.968 -2.416C0.955 -2.468 0.952 -2.519 0.942 -2.571C0.931 -2.623 0.919 -2.675 0.903 -2.727C0.886 -2.779 0.863 -2.831 0.844 -2.883C0.826 -2.935 0.805 -3.004 0.792 -3.039C0.779 -3.074 0.774 -3.074 0.766 -3.091C0.759 -3.108 0.754 -3.126 0.747 -3.143C0.739 -3.160 0.728 -3.177 0.721 -3.195C0.713 -3.212 0.709 -3.229 0.701 -3.247C0.694 -3.264 0.683 -3.281 0.675 -3.299C0.668 -3.316 0.663 -3.333 0.656 -3.351C0.648 -3.368 0.640 -3.385 0.630 -3.403C0.620 -3.420 0.608 -3.437 0.597 -3.455C0.587 -3.472 0.577 -3.489 0.565 -3.506C0.553 -3.524 0.537 -3.541 0.526 -3.558C0.515 -3.576 0.511 -3.593 0.500 -3.610C0.489 -3.628 0.475 -3.645 0.461 -3.662C0.447 -3.680 0.431 -3.697 0.416 -3.714C0.400 -3.732 0.386 -3.749 0.370 -3.766C0.354 -3.784 0.337 -3.801 0.318 -3.818C0.300 -3.835 0.313 -3.848 0.260 -3.870C0.207 -3.892 0.043 -3.937 0.000 -3.950C-0.043 -3.937 -0.207 -3.892 -0.260 -3.870C-0.313 -3.848 -0.300 -3.835 -0.318 -3.818C-0.337 -3.801 -0.354 -3.784 -0.370 -3.766C-0.386 -3.749 -0.400 -3.732 -0.416 -3.714C-0.431 -3.697 -0.447 -3.680 -0.461 -3.662C-0.475 -3.645 -0.489 -3.628 -0.500 -3.610C-0.511 -3.593 -0.515 -3.576 -0.526 -3.558C-0.537 -3.541 -0.553 -3.524 -0.565 -3.506C-0.577 -3.489 -0.587 -3.472 -0.597 -3.455C-0.608 -3.437 -0.620 -3.420 -0.630 -3.403C-0.640 -3.385 -0.648 -3.368 -0.656 -3.351C-0.663 -3.333 -0.668 -3.316 -0.675 -3.299C-0.683 -3.281 -0.694 -3.264 -0.701 -3.247C-0.709 -3.229 -0.713 -3.212 -0.721 -3.195C-0.728 -3.177 -0.739 -3.160 -0.747 -3.143C-0.754 -3.126 -0.759 -3.108 -0.766 -3.091C-0.774 -3.074 -0.779 -3.074 -0.792 -3.039C-0.805 -3.004 -0.826 -2.935 -0.844 -2.883C-0.863 -2.831 -0.886 -2.779 -0.903 -2.727C-0.919 -2.675 -0.931 -2.623 -0.942 -2.571C-0.952 -2.519 -0.955 -2.468 -0.968 -2.416C-0.981 -2.364 -1.010 -2.312 -1.019 -2.260C-1.029 -2.208 -1.016 -2.156 -1.026 -2.104C-1.036 -2.052 -1.070 -2.000 -1.078 -1.948C-1.085 -1.896 -1.066 -1.844 -1.071 -1.792C-1.077 -1.740 -1.101 -1.688 -1.110 -1.636C-1.120 -1.584 -1.127 -1.532 -1.130 -1.481C-1.133 -1.429 -1.130 -1.377 -1.130 -1.325C-1.130 -1.273 -1.126 -1.221 -1.130 -1.169C-1.134 -1.117 -1.149 -1.065 -1.156 -1.013C-1.162 -0.961 -1.166 -0.909 -1.169 -0.857C-1.172 -0.805 -1.173 -0.753 -1.175 -0.701C-1.177 -0.649 -1.182 -0.597 -1.182 -0.545C-1.182 -0.494 -1.177 -0.481 -1.175 -0.390C-1.173 -0.299 -1.171 -0.065 -1.170 0.000Z',
    'noi': 'M-2.17 0C-2.171 -0.052 -2.174 -0.242 -2.175 -0.312C-2.176 -0.381 -2.176 -0.381 -2.175 -0.416C-2.174 -0.450 -2.169 -0.485 -2.169 -0.519C-2.169 -0.554 -2.174 -0.589 -2.175 -0.623C-2.176 -0.658 -2.175 -0.693 -2.175 -0.727C-2.175 -0.762 -2.180 -0.797 -2.175 -0.831C-2.171 -0.866 -2.154 -0.900 -2.149 -0.935C-2.145 -0.970 -2.149 -1.004 -2.149 -1.039C-2.149 -1.074 -2.150 -1.108 -2.149 -1.143C-2.148 -1.177 -2.144 -1.212 -2.143 -1.247C-2.142 -1.281 -2.144 -1.316 -2.143 -1.351C-2.142 -1.385 -2.139 -1.420 -2.136 -1.455C-2.134 -1.489 -2.132 -1.524 -2.130 -1.558C-2.128 -1.593 -2.126 -1.628 -2.123 -1.662C-2.121 -1.697 -2.122 -1.732 -2.117 -1.766C-2.111 -1.801 -2.095 -1.835 -2.091 -1.870C-2.087 -1.905 -2.092 -1.939 -2.091 -1.974C-2.090 -2.009 -2.088 -2.043 -2.084 -2.078C-2.081 -2.113 -2.076 -2.147 -2.071 -2.182C-2.067 -2.216 -2.064 -2.251 -2.058 -2.286C-2.053 -2.320 -2.044 -2.355 -2.039 -2.390C-2.034 -2.424 -2.031 -2.459 -2.026 -2.494C-2.021 -2.528 -2.013 -2.563 -2.006 -2.597C-2.000 -2.632 -1.992 -2.667 -1.987 -2.701C-1.982 -2.736 -1.981 -2.771 -1.974 -2.805C-1.968 -2.840 -1.955 -2.874 -1.948 -2.909C-1.942 -2.944 -1.942 -2.978 -1.935 -3.013C-1.929 -3.048 -1.918 -3.082 -1.909 -3.117C-1.900 -3.152 -1.891 -3.186 -1.883 -3.221C-1.876 -3.255 -1.872 -3.290 -1.864 -3.325C-1.855 -3.359 -1.840 -3.394 -1.831 -3.429C-1.823 -3.463 -1.821 -3.498 -1.812 -3.532C-1.802 -3.567 -1.785 -3.602 -1.773 -3.636C-1.761 -3.671 -1.751 -3.706 -1.740 -3.740C-1.729 -3.775 -1.720 -3.810 -1.708 -3.844C-1.696 -3.879 -1.680 -3.913 -1.669 -3.948C-1.658 -3.983 -1.653 -4.017 -1.643 -4.052C-1.633 -4.087 -1.624 -4.121 -1.610 -4.156C-1.596 -4.190 -1.575 -4.225 -1.558 -4.260C-1.542 -4.294 -1.526 -4.329 -1.513 -4.364C-1.500 -4.398 -1.495 -4.433 -1.481 -4.468C-1.466 -4.502 -1.442 -4.537 -1.429 -4.571C-1.416 -4.606 -1.416 -4.641 -1.403 -4.675C-1.390 -4.710 -1.367 -4.745 -1.351 -4.779C-1.334 -4.814 -1.319 -4.848 -1.305 -4.883C-1.291 -4.918 -1.279 -4.952 -1.266 -4.987C-1.253 -5.022 -1.240 -5.056 -1.227 -5.091C-1.214 -5.126 -1.202 -5.160 -1.188 -5.195C-1.174 -5.229 -1.158 -5.264 -1.143 -5.299C-1.128 -5.333 -1.113 -5.368 -1.097 -5.403C-1.082 -5.437 -1.064 -5.472 -1.052 -5.506C-1.040 -5.541 -1.037 -5.576 -1.026 -5.610C-1.015 -5.645 -1.000 -5.680 -0.987 -5.714C-0.974 -5.749 -0.960 -5.784 -0.948 -5.818C-0.936 -5.853 -0.926 -5.887 -0.916 -5.922C-0.905 -5.957 -0.894 -5.991 -0.883 -6.026C-0.872 -6.061 -0.860 -6.095 -0.851 -6.130C-0.841 -6.165 -0.834 -6.199 -0.825 -6.234C-0.815 -6.268 -0.802 -6.303 -0.792 -6.338C-0.782 -6.372 -0.775 -6.407 -0.766 -6.442C-0.758 -6.476 -0.748 -6.511 -0.740 -6.545C-0.733 -6.580 -0.729 -6.615 -0.721 -6.649C-0.712 -6.684 -0.697 -6.719 -0.688 -6.753C-0.680 -6.788 -0.675 -6.823 -0.669 -6.857C-0.662 -6.892 -0.655 -6.926 -0.649 -6.961C-0.644 -6.996 -0.641 -7.030 -0.636 -7.065C-0.632 -7.100 -0.629 -7.134 -0.623 -7.169C-0.618 -7.203 -0.610 -7.238 -0.604 -7.273C-0.597 -7.307 -0.590 -7.342 -0.584 -7.377C-0.579 -7.411 -0.576 -7.446 -0.571 -7.481C-0.567 -7.515 -0.561 -7.550 -0.558 -7.584C-0.556 -7.619 -0.560 -7.654 -0.558 -7.688C-0.557 -7.723 -0.556 -7.758 -0.552 -7.792C-0.548 -7.827 -0.537 -7.861 -0.532 -7.896C-0.528 -7.931 -0.527 -7.965 -0.526 -8.000C-0.525 -8.035 -0.526 -8.069 -0.526 -8.104C-0.526 -8.139 -0.527 -8.173 -0.526 -8.208C-0.525 -8.242 -0.522 -8.277 -0.519 -8.312C-0.517 -8.346 -0.515 -8.381 -0.513 -8.416C-0.511 -8.450 -0.509 -8.422 -0.506 -8.519C-0.504 -8.617 -0.501 -8.920 -0.500 -9.000H0.5C0.501 -8.920 0.504 -8.617 0.506 -8.519C0.509 -8.422 0.511 -8.450 0.513 -8.416C0.515 -8.381 0.517 -8.346 0.519 -8.312C0.522 -8.277 0.525 -8.242 0.526 -8.208C0.527 -8.173 0.526 -8.139 0.526 -8.104C0.526 -8.069 0.525 -8.035 0.526 -8.000C0.527 -7.965 0.528 -7.931 0.532 -7.896C0.537 -7.861 0.548 -7.827 0.552 -7.792C0.556 -7.758 0.557 -7.723 0.558 -7.688C0.560 -7.654 0.556 -7.619 0.558 -7.584C0.561 -7.550 0.567 -7.515 0.571 -7.481C0.576 -7.446 0.579 -7.411 0.584 -7.377C0.590 -7.342 0.597 -7.307 0.604 -7.273C0.610 -7.238 0.618 -7.203 0.623 -7.169C0.629 -7.134 0.632 -7.100 0.636 -7.065C0.641 -7.030 0.644 -6.996 0.649 -6.961C0.655 -6.926 0.662 -6.892 0.669 -6.857C0.675 -6.823 0.680 -6.788 0.688 -6.753C0.697 -6.719 0.712 -6.684 0.721 -6.649C0.729 -6.615 0.733 -6.580 0.740 -6.545C0.748 -6.511 0.758 -6.476 0.766 -6.442C0.775 -6.407 0.782 -6.372 0.792 -6.338C0.802 -6.303 0.815 -6.268 0.825 -6.234C0.834 -6.199 0.841 -6.165 0.851 -6.130C0.860 -6.095 0.872 -6.061 0.883 -6.026C0.894 -5.991 0.905 -5.957 0.916 -5.922C0.926 -5.887 0.936 -5.853 0.948 -5.818C0.960 -5.784 0.974 -5.749 0.987 -5.714C1.000 -5.680 1.015 -5.645 1.026 -5.610C1.037 -5.576 1.040 -5.541 1.052 -5.506C1.064 -5.472 1.082 -5.437 1.097 -5.403C1.113 -5.368 1.128 -5.333 1.143 -5.299C1.158 -5.264 1.174 -5.229 1.188 -5.195C1.202 -5.160 1.214 -5.126 1.227 -5.091C1.240 -5.056 1.253 -5.022 1.266 -4.987C1.279 -4.952 1.291 -4.918 1.305 -4.883C1.319 -4.848 1.334 -4.814 1.351 -4.779C1.367 -4.745 1.390 -4.710 1.403 -4.675C1.416 -4.641 1.416 -4.606 1.429 -4.571C1.442 -4.537 1.466 -4.502 1.481 -4.468C1.495 -4.433 1.500 -4.398 1.513 -4.364C1.526 -4.329 1.542 -4.294 1.558 -4.260C1.575 -4.225 1.596 -4.190 1.610 -4.156C1.624 -4.121 1.633 -4.087 1.643 -4.052C1.653 -4.017 1.658 -3.983 1.669 -3.948C1.680 -3.913 1.696 -3.879 1.708 -3.844C1.720 -3.810 1.729 -3.775 1.740 -3.740C1.751 -3.706 1.761 -3.671 1.773 -3.636C1.785 -3.602 1.802 -3.567 1.812 -3.532C1.821 -3.498 1.823 -3.463 1.831 -3.429C1.840 -3.394 1.855 -3.359 1.864 -3.325C1.872 -3.290 1.876 -3.255 1.883 -3.221C1.891 -3.186 1.900 -3.152 1.909 -3.117C1.918 -3.082 1.929 -3.048 1.935 -3.013C1.942 -2.978 1.942 -2.944 1.948 -2.909C1.955 -2.874 1.968 -2.840 1.974 -2.805C1.981 -2.771 1.982 -2.736 1.987 -2.701C1.992 -2.667 2.000 -2.632 2.006 -2.597C2.013 -2.563 2.021 -2.528 2.026 -2.494C2.031 -2.459 2.034 -2.424 2.039 -2.390C2.044 -2.355 2.053 -2.320 2.058 -2.286C2.064 -2.251 2.067 -2.216 2.071 -2.182C2.076 -2.147 2.081 -2.113 2.084 -2.078C2.088 -2.043 2.090 -2.009 2.091 -1.974C2.092 -1.939 2.087 -1.905 2.091 -1.870C2.095 -1.835 2.111 -1.801 2.117 -1.766C2.122 -1.732 2.121 -1.697 2.123 -1.662C2.126 -1.628 2.128 -1.593 2.130 -1.558C2.132 -1.524 2.134 -1.489 2.136 -1.455C2.139 -1.420 2.142 -1.385 2.143 -1.351C2.144 -1.316 2.142 -1.281 2.143 -1.247C2.144 -1.212 2.148 -1.177 2.149 -1.143C2.150 -1.108 2.149 -1.074 2.149 -1.039C2.149 -1.004 2.145 -0.970 2.149 -0.935C2.154 -0.900 2.171 -0.866 2.175 -0.831C2.180 -0.797 2.175 -0.762 2.175 -0.727C2.175 -0.693 2.176 -0.658 2.175 -0.623C2.174 -0.589 2.169 -0.554 2.169 -0.519C2.169 -0.485 2.174 -0.450 2.175 -0.416C2.176 -0.381 2.176 -0.381 2.175 -0.312C2.174 -0.242 2.171 -0.052 2.170 0.000H1.16C1.159 -0.052 1.157 -0.242 1.156 -0.312C1.155 -0.381 1.156 -0.381 1.156 -0.416C1.156 -0.450 1.156 -0.485 1.156 -0.519C1.156 -0.554 1.156 -0.589 1.156 -0.623C1.156 -0.658 1.157 -0.693 1.156 -0.727C1.155 -0.762 1.149 -0.797 1.149 -0.831C1.149 -0.866 1.155 -0.900 1.156 -0.935C1.157 -0.970 1.156 -1.004 1.156 -1.039C1.156 -1.074 1.157 -1.108 1.156 -1.143C1.155 -1.177 1.152 -1.212 1.149 -1.247C1.147 -1.281 1.145 -1.316 1.143 -1.351C1.141 -1.385 1.139 -1.420 1.136 -1.455C1.134 -1.489 1.132 -1.524 1.130 -1.558C1.128 -1.593 1.127 -1.628 1.123 -1.662C1.120 -1.697 1.115 -1.732 1.110 -1.766C1.106 -1.801 1.102 -1.835 1.097 -1.870C1.093 -1.905 1.088 -1.939 1.084 -1.974C1.081 -2.009 1.081 -2.043 1.078 -2.078C1.075 -2.113 1.069 -2.147 1.065 -2.182C1.061 -2.216 1.057 -2.251 1.052 -2.286C1.047 -2.320 1.038 -2.355 1.032 -2.390C1.027 -2.424 1.024 -2.459 1.019 -2.494C1.015 -2.528 1.014 -2.563 1.006 -2.597C0.999 -2.632 0.984 -2.667 0.974 -2.701C0.964 -2.736 0.955 -2.771 0.948 -2.805C0.942 -2.840 0.942 -2.874 0.935 -2.909C0.929 -2.944 0.918 -2.978 0.909 -3.013C0.900 -3.048 0.893 -3.082 0.883 -3.117C0.873 -3.152 0.859 -3.186 0.851 -3.221C0.842 -3.255 0.840 -3.290 0.831 -3.325C0.823 -3.359 0.812 -3.394 0.799 -3.429C0.786 -3.463 0.765 -3.498 0.753 -3.532C0.741 -3.567 0.739 -3.602 0.727 -3.636C0.715 -3.671 0.695 -3.706 0.682 -3.740C0.669 -3.775 0.660 -3.810 0.649 -3.844C0.639 -3.879 0.630 -3.913 0.617 -3.948C0.604 -3.983 0.587 -4.017 0.571 -4.052C0.556 -4.087 0.540 -4.121 0.526 -4.156C0.512 -4.190 0.501 -4.225 0.487 -4.260C0.473 -4.294 0.456 -4.329 0.442 -4.364C0.427 -4.398 0.416 -4.433 0.403 -4.468C0.390 -4.502 0.379 -4.537 0.364 -4.571C0.348 -4.606 0.329 -4.641 0.312 -4.675C0.294 -4.710 0.273 -4.745 0.260 -4.779C0.247 -4.814 0.247 -4.848 0.234 -4.883C0.221 -4.918 0.195 -4.952 0.182 -4.987C0.169 -5.022 0.169 -5.056 0.156 -5.091C0.143 -5.126 0.113 -5.177 0.104 -5.195L0 -5.48L-0.104 -5.195C-0.113 -5.177 -0.143 -5.126 -0.156 -5.091C-0.169 -5.056 -0.169 -5.022 -0.182 -4.987C-0.195 -4.952 -0.221 -4.918 -0.234 -4.883C-0.247 -4.848 -0.247 -4.814 -0.260 -4.779C-0.273 -4.745 -0.294 -4.710 -0.312 -4.675C-0.329 -4.641 -0.348 -4.606 -0.364 -4.571C-0.379 -4.537 -0.390 -4.502 -0.403 -4.468C-0.416 -4.433 -0.427 -4.398 -0.442 -4.364C-0.456 -4.329 -0.473 -4.294 -0.487 -4.260C-0.501 -4.225 -0.512 -4.190 -0.526 -4.156C-0.540 -4.121 -0.556 -4.087 -0.571 -4.052C-0.587 -4.017 -0.604 -3.983 -0.617 -3.948C-0.630 -3.913 -0.639 -3.879 -0.649 -3.844C-0.660 -3.810 -0.669 -3.775 -0.682 -3.740C-0.695 -3.706 -0.715 -3.671 -0.727 -3.636C-0.739 -3.602 -0.741 -3.567 -0.753 -3.532C-0.765 -3.498 -0.786 -3.463 -0.799 -3.429C-0.812 -3.394 -0.823 -3.359 -0.831 -3.325C-0.840 -3.290 -0.842 -3.255 -0.851 -3.221C-0.859 -3.186 -0.873 -3.152 -0.883 -3.117C-0.893 -3.082 -0.900 -3.048 -0.909 -3.013C-0.918 -2.978 -0.929 -2.944 -0.935 -2.909C-0.942 -2.874 -0.942 -2.840 -0.948 -2.805C-0.955 -2.771 -0.964 -2.736 -0.974 -2.701C-0.984 -2.667 -0.999 -2.632 -1.006 -2.597C-1.014 -2.563 -1.015 -2.528 -1.019 -2.494C-1.024 -2.459 -1.027 -2.424 -1.032 -2.390C-1.038 -2.355 -1.047 -2.320 -1.052 -2.286C-1.057 -2.251 -1.061 -2.216 -1.065 -2.182C-1.069 -2.147 -1.075 -2.113 -1.078 -2.078C-1.081 -2.043 -1.081 -2.009 -1.084 -1.974C-1.088 -1.939 -1.093 -1.905 -1.097 -1.870C-1.102 -1.835 -1.106 -1.801 -1.110 -1.766C-1.115 -1.732 -1.120 -1.697 -1.123 -1.662C-1.127 -1.628 -1.128 -1.593 -1.130 -1.558C-1.132 -1.524 -1.134 -1.489 -1.136 -1.455C-1.139 -1.420 -1.141 -1.385 -1.143 -1.351C-1.145 -1.316 -1.147 -1.281 -1.149 -1.247C-1.152 -1.212 -1.155 -1.177 -1.156 -1.143C-1.157 -1.108 -1.156 -1.074 -1.156 -1.039C-1.156 -1.004 -1.157 -0.970 -1.156 -0.935C-1.155 -0.900 -1.149 -0.866 -1.149 -0.831C-1.149 -0.797 -1.155 -0.762 -1.156 -0.727C-1.157 -0.693 -1.156 -0.658 -1.156 -0.623C-1.156 -0.589 -1.156 -0.554 -1.156 -0.519C-1.156 -0.485 -1.156 -0.450 -1.156 -0.416C-1.156 -0.381 -1.155 -0.381 -1.156 -0.312C-1.157 -0.242 -1.159 -0.052 -1.160 0.000Z',
}

# Buttons: inset w/2 from the floor, then every 2w. The same five rows on every part.
# Leg buttons of nai and noi measured at 1.67 and 1.665 w from centre: one spread, 5/3 w.
BUTTONS = {
    'nei': [(0, -0.5), (0, -2.5), (0, -4.5), (0, -6.5), (0, -8.5)],
    'nai': [(-1.667, -0.5), (-1.475, -2.5), (0, -4.5), (1.475, -2.5), (1.667, -0.5)],
    'noi': [(-1.667, -0.5), (-1.52, -2.5), (-0.93, -4.5), (0, -6.5), (0, -8.5), (0.93, -4.5), (1.52, -2.5), (1.667, -0.5)],
}

# Suggested builds: (part, x, y, rotation) with the part's foot centre at x, y. Rotations in 90 degree steps,
# so every drawing opens in the field. Where parts meet, their buttons sit on the same rows.
DRAWINGS = {
    'collar': ('-7 -7 14 9', [('nai', -5, 0, 0), ('nai', -1.667, -1, 180), ('nai', 1.667, 0, 0), ('nai', 5, -1, 180)]),
    'cuff': ('-3 -14 6 15', [('nei', -1.667, 0, 0), ('nei', 1.667, 0, 0), ('nai', 0, -8, 0)]),
    'headpiece': ('-6 -6 12 7', [('nai', -3.333, 0, 0), ('nai', 0, 0, 0), ('nai', 3.333, 0, 0)]),
    'harness': ('-5.5 -14 11 15', [('nai', 0, -8, 0), ('nei', -4.5, -8.5, 90), ('noi', 0, 0, 0)]),
    'skirt': ('-5 -14 10 15', [('nai', -1.667, -8, 0), ('nai', 1.667, -8, 0), ('nei', -3.333, 0, 0), ('nei', 0, 0, 0), ('nei', 3.333, 0, 0)]),
    'column': ('-3 -14 6 15', [('nai', 0, 0, 0), ('nai', 0, -2, 0), ('nai', 0, -4, 0), ('nai', 0, -6, 0), ('nai', 0, -8, 0)]),
    'structure': ('-5.5 -15 11 16', [('noi', -1.667, 0, 0), ('noi', 1.667, 0, 0), ('nei', -4.5, -8.5, 90), ('nai', 0, -9, 0)]),
}

NAV = [('shop', 'shop.html'), ('collectibles', 'collectibles.html'), ('worlds', 'worlds.html'), ('the wall', 'wall.html'), ('bag', 'bag.html')]

# Secondary lines for an Asia-first audience. To be checked by native speakers before launch.
CJK = {
    'descriptor': ('自己搭建的可穿戴建筑', '自分で組み立てる、着る建築'),
    'what': ('什么是 neinainoi？', 'neinainoi とは？'),
    'which': ('你是哪一个？', 'あなたはどれ？'),
    'build': ('搭一个', '組んでみて'),
}


def cjk(key, cls='cjk'):
    zh, ja = CJK[key]
    return f'<span class="{cls}"><span lang="zh-Hans">{zh}</span><span lang="ja">{ja}</span></span>'


# --- builds as codes, the same format as field.js (letter, quarter turns, x, y on a half-unit grid)
LETTER = {'nei': 'i', 'nai': 'u', 'noi': 'y'}


def b36(n):
    digits = '0123456789abcdefghijklmnopqrstuvwxyz'
    n = int(round(n * 60)) + 23328
    return digits[n // 1296] + digits[n // 36 % 36] + digits[n % 36]


def build_code(name):
    """The share code of a drawing: per part a letter, quarter turns, then x and y (field.js reads the same)."""
    _, items = DRAWINGS[name]
    return 'b-' + ''.join(f'{LETTER[p]}{(r // 90) % 4}{b36(x)}{b36(y)}' for p, x, y, r in items)


def drawing(name):
    box, items = DRAWINGS[name]
    paths = ''.join(
        f'<path class="shape" transform="translate({x} {y}) rotate({r})" d="{PARTS[p]}"/>'
        for p, x, y, r in items)
    return f'<svg viewBox="{box}" data-fit role="img" aria-label="a possible {e(name)}">{paths}</svg>'


def page(file, title, body, cls='', current='', field=False):
    nav = ''.join(
        f'<a href="{href}"{" aria-current=page" if label == current else ""}>{label}{" <span data-bag>0</span>" if label == "bag" else ""}</a>'
        for label, href in NAV)
    scripts = '<script src="app.js" defer></script>'
    if field:
        scripts = f'<script>window.NNN_PARTS={json.dumps(PARTS)};window.NNN_BUTTONS={json.dumps(BUTTONS)}</script><script src="field.js" defer></script>' + scripts
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{e(title)}</title>
<meta name="theme-color" content="#EEF0F2">
<link rel="icon" href="favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="site.css">
</head>
<body class="{cls}">
<header class="bar">
  <a class="home" href="index.html" aria-label="neinainoi home">{WORDMARK.replace('class="name" ', '')}</a>
  <nav aria-label="main">{nav}</nav>
</header>
{body}
<footer class="foot">
  <a href="all.html">index</a><a href="all.html#shipping">shipping</a><a href="mailto:hello@neinainoi.com">contact</a>
  <a href="https://www.instagram.com/nei.nai.noi/">instagram @nei.nai.noi</a><a href="all.html#xiaohongshu">[xiaohongshu]</a><a href="all.html#legal">[legal]</a>
  <span class="preview">private preview. not public.</span>
</footer>
{scripts}
</body>
</html>
'''
    (HERE / file).write_text(out)


def signup():
    return '''<form class="signup" action="/api/subscribe" method="post">
      <label class="hide" for="email">email</label>
      <input id="email" type="email" name="email" placeholder="email" autocomplete="email" required>
      <input class="hide" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn" type="submit">join</button>
    </form>
    <p class="mono done" role="status" hidden></p>'''


# the three parts with their letters: nei I, nai U, noi Y. drawn the way they stand (founder's call)
GLYPH = {
    # every box ends at the floor (y=0), so the three stand on one line
    'nei': ('I', '-0.6 -9.1 1.2 9.1'),
    'nai': ('U', '-2.25 -5.1 4.5 5.1'),
    'noi': ('Y', '-2.25 -9.1 4.5 9.1'),
}


def glyph(part, cls='glyph'):
    letter, box = GLYPH[part]
    x, y, w, h = map(float, box.split())
    # sized in units of w (--u), so every part is drawn at the same scale
    return (f'<svg class="{cls}" viewBox="{box}" style="width:calc({w} * var(--u));height:calc({h} * var(--u))" role="img" aria-label="{part}, {letter}">'
            f'<path class="shape" d="{PARTS[part]}"/></svg>')


def field(start='', home=False):
    """The builder. On the home page it does not write to the address; on build.html it does, for shared links."""
    adders = ''.join(f'<button class="chip add" data-addpart="{p}">{glyph(p, "glyph sm")}<span>{p}</span></button>' for p in GLYPH)
    counts = ''.join(f'<span>{glyph(p, "glyph sm")} {p} <b data-out="{p}">0</b></span>' for p in GLYPH)
    return (f'<div class="field" data-field{" data-nohash" if home else ""} data-start="{start}">'
            f'<div class="field-stage"><input type="file" accept="image/*" data-photo-in class="hide" id="photo-{"h" if home else "b"}"></div>'
            f'<div class="chips adders">{adders}</div>'
            f'<div class="field-side"><div class="counts mono">{counts}<span>joined buttons <b data-out="joins">0</b></span></div>'
            f'<p class="mono">kit you need: [_] <span class="confirm">(when kit contents are set)</span></p>'
            f'<div class="chips"><button class="chip" data-turn>turn</button><button class="chip" data-remove>remove</button><button class="chip" data-clear>clear</button></div>'
            f'<div class="chips"><label class="chip" for="photo-{"h" if home else "b"}">your photo</label><button class="chip" data-photo-off hidden>no photo</button>'
            f'<button class="chip" data-save>save image</button><button class="chip" data-print>print</button><button class="chip" data-copy>copy link</button></div>'
            f'<p class="mono hint">put your photo behind it, build on yourself, save it and post it.</p></div></div>')


SIZE_WORD = {'s': 'small', 'm': 'medium', 'l': 'large'}
LOOK_BUILD = {'harness': 'harness', 'column': 'column', 'pair': 'skirt', 'terrace': 'structure'}


def look_url(l):
    return f'look-{l["no"]}.html'


def look_card(l):
    return (f'<a class="look" href="{look_url(l)}"><div class="frame"><img src="{l["img"]}" alt="{e(l["alt"])}" loading="lazy"></div>'
            f'<div class="cap"><span>no. {l["no"]} {e(l["name"])}</span><span>{e(l["price"])}</span></div></a>')


def kit_book(k):
    items = []
    for item in k['becomes']:
        if item[0] == 'shot':
            items.append(f'<a class="bk" href="shop.html#kit-{k["size"]}"><div class="frame"><img src="{item[1]}" alt="a look from kit {k["size"]}" loading="lazy"></div><span class="mono">{e(item[2])}</span></a>')
        else:
            code = build_code(item[1])
            href = f'build.html#{code}' if code else 'build.html'
            items.append(f'<a class="bk" href="{href}"><div class="frame draw">{drawing(item[1])}</div><span class="mono">{e(item[1])}</span></a>')
    items.append('<a class="bk you" href="build.html"><div class="frame"><span>+ yours</span></div><span class="mono">build it</span></a>')
    return f'<div class="kc-book" aria-label="what kit {k["size"]} becomes">{"".join(items)}</div>'


def kit_compare(k):
    rows = ''.join(f'<li>{glyph(p, "glyph sm")}<span>{p}</span><span class="n">[_]</span></li>' for p in GLYPH)
    s = k['size']
    return (f'<article class="kc {s}">'
            f'<a class="kc-head" href="shop.html#kit-{s}"><span class="letter">{SIZE_WORD[s]}</span><span class="mono">{e(k["says"].split(". ", 1)[1])}</span></a>'
            f'<ul class="kc-parts" aria-label="in kit {s}">{rows}</ul>'
            f'<div class="kc-foot"><span class="mono">kit {s}</span><span class="mono">{e(k["price"])}</span></div>'
            f'{kit_book(k)}'
            f'<a class="btn ghost" href="shop.html#kit-{s}">see kit {s}</a></article>')


def c_url(c):
    return f'{c["no"].replace(" ", "")}.html'


def collectible(c):
    """A collectible on the home page and the collectibles page: who made what, how many are left."""
    return (f'<a class="cb {c["size"]}" href="{c_url(c)}"><div class="frame"><img src="img/seal-ink.svg" alt=""></div>'
            f'<figcaption><span>{e(c["no"])}</span><span>{e(c["by"])}</span><span>{e(c["what"])}</span>'
            f'<span class="row"><span>{e(c["left"])}</span><span>{e(c["price"])}</span></span></figcaption></a>')


YOU = '<a class="cb you" href="mailto:hello@neinainoi.com"><span class="big">+ you</span><span class="mono">make one with us. hello@neinainoi.com</span></a>'

L, K, W = DATA['looks'], DATA['kits'], DATA['worlds']
CH, DROP = DATA['challenge'], DATA['drop']
NAME = WORDMARK.replace('class="name" ', '')

HERO = f'''<section class="hero" aria-label="neinainoi looks">
  <div class="ph p1"><img src="{L[0]["img"]}" alt="{e(L[0]["alt"])}"></div>
  <div class="ph p2"><video autoplay muted loop playsinline poster="media/series-001-poster.jpg" aria-label="black and white film. two people at a railing in neinainoi looks while others walk past."><source src="media/series-001.mp4" type="video/mp4"><source src="media/series-001.webm" type="video/webm"></video></div>
  <div class="ph p3"><img src="{L[1]["img"]}" alt="{e(L[1]["alt"])}"></div>
  <div class="ph p4"><img src="{L[2]["img"]}" alt="{e(L[2]["alt"])}"></div>
  {glyph("noi", "creature c1")}
  <img class="seal" src="img/seal-red.png" alt="">
  <a class="hero-go btn" href="#build-one">build one</a>
  <div class="name">{NAME}</div>
  <p class="vline">wearable architecture you build yourself.</p>
  {cjk("descriptor", "cjk vline2")}
</section>'''

TRIO = ''.join(
    f'<figure>{glyph(p, "glyph xl")}<figcaption><span class="big">{p}</span><span class="mono">{say}</span></figcaption></figure>'
    for p, say in [('nei', 'I. a bar.'), ('nai', 'U. an arch.'), ('noi', 'Y. a wishbone.')])


def wall_item(x, big=False):
    code = build_code(x['build']) if x.get('build') else None
    recipe = f'<a class="mono recipe" href="build.html#{code}">open the build</a>' if code else ''
    by = f'  {e(x["by"])}' if big else ''
    return (f'<figure data-world="{x["world"]}"><img src="{x["img"]}" alt="a look made by someone else, {x["no"]}" loading="lazy">'
            f'<figcaption>no. {x["no"]}{by}</figcaption>{recipe if big else ""}</figure>')


WAYS = ''.join(f'<li><a href="worlds.html#{e(w).replace(" ", "-")}">{e(w)}</a></li>' for w, _ in DATA['ways'])
HARNESS = build_code('harness')

# home: the project first, the shop as its end. each section has its own composition.
page('index.html', 'neinainoi', f'''
<main>
{HERO}

<section class="sec parts3" aria-label="what is neinainoi">
  <h2 class="big">what is neinainoi?</h2>{cjk("what", "cjk side")}
  <p class="lead">three soft parts: nei, nai and noi. you join them on your body and build what you wear, over your clothes or on skin. take it apart. build it again.</p>
  <div class="trio">{TRIO}</div>
</section>

<section class="sec play" id="build-one">
  <div class="play-text"><h2 class="huge play-title">build one.</h2>{cjk("build")}
    <p class="mono">drag the parts. tap one twice to turn it. they join where their buttons meet.</p></div>
  {field(start=HARNESS, home=True)}
</section>

<section class="sec looks-sec">
  <h2 class="vtitle">looks</h2>
  <div><div class="looks">{"".join(look_card(l) for l in L)}</div>
  <p class="mono" style="margin-top:16px">shot by us. each look comes as its parts, numbered. <a href="shop.html">all looks</a></p></div>
</section>

<section class="sec made">
  <div class="made-in">
    <div class="frame"><span class="mono">[knitting footage: a part leaving the machine, flat, then snapped on a body]</span></div>
    <div><p class="num">[process name]</p><h2 class="big">knitted whole.</h2>
      <p class="mono">each part comes off the machine in one piece. no cutting, no sewing. <span class="confirm">[to confirm before launch]</span></p>
      <p class="mono">every piece is numbered.</p></div>
  </div>
</section>

<section class="sec">
  <h2 class="big">kits</h2>
  <div class="compare">{"".join(kit_compare(k) for k in K)}</div>
</section>

<section class="sec worlds-sec">
  <h2 class="huge q">which one are you?</h2>{cjk("which")}
  <p class="lead">the same look, worn by different people, says different things. add it to your clothes or wear it alone. <a href="worlds.html">see how</a></p>
  <ul class="ways">{WAYS}</ul>
</section>

<section class="sec wall-sec">
  <div class="wall">{"".join(wall_item(x) for x in DATA["wall"])}</div>
  <div class="wall-over"><h2 class="big">the wall</h2><p class="mono">made by you. numbered by us. tag @nei.nai.noi. <a href="wall.html">all of it</a></p></div>
  <div class="challenge"><span class="mono">this week</span><p class="big">{e(CH["title"])}</p><span class="mono">{e(CH["tag"])}  until {e(CH["until"])}</span></div>
</section>

<section class="sec drop-sec">
  <div class="drop-num"><span class="mono">drop</span><span class="num-huge">{e(DROP["no"])}</span><span class="mono">{e(DROP["date"])}</span></div>
  <div><h2 class="big">collectibles</h2><p class="mono">made by others, for the snap. few of each. <a href="collectibles.html">all collectibles</a></p>
  <div class="collabs">{"".join(collectible(c) for c in DATA["collectibles"][:3])}</div></div>
</section>

<section class="sec join-sec">
  <p class="big">get each drop early.</p>{signup()}
</section>
</main>''', cls='cobalt', field=True)

# look pages: everything about one look
for l in L:
    bname = LOOK_BUILD.get(l['name'])
    code = build_code(bname) if bname else None
    draw = f'<div class="pd-draw">{drawing(bname)}</div>' if bname else '<div class="pd-draw empty mono">[drawing of this build]</div>'
    open_build = f'<a class="btn ghost" href="build.html#{code}">open it in the field</a>' if code else ''
    rows = ''.join(f'<li>{glyph(p, "glyph sm")}<span>{p}</span><span class="n">[_]</span></li>' for p in GLYPH)
    page(look_url(l), f'no. {l["no"]} {l["name"]}, neinainoi', f'''
<main class="pd">
  <section class="pd-gallery" aria-label="photographs">
    <div class="pd-main"><img src="{l["img"]}" alt="{e(l["alt"])}"></div>
    <div class="pd-more"><div class="ph mono">[photo 2]</div><div class="ph mono">[photo 3]</div><div class="ph mono">[film]</div></div>
  </section>
  <section class="pd-info">
    <p class="mono">no. {l["no"]}</p>
    <h1 class="huge">{e(l["name"])}</h1>
    <div class="pd-buy"><span class="price">{e(l["price"])}</span><button class="btn" data-add="look {l["no"]} {e(l["name"])}">add to bag</button></div>
    <p class="mono">no size. no season. no gender.</p>
    <h2 class="mono h">what is in it</h2><ul class="kc-parts">{rows}</ul>
    <p class="mono">comes in kit {l["kit"]}. <a href="shop.html#kit-{l["kit"]}">see kit {l["kit"]}</a></p>
    {draw}{open_build}
    <h2 class="mono h">ways to wear it</h2><p class="mono">[three ways, photographed]</p>
    <h2 class="mono h">made</h2><p class="mono">knitted whole. <span class="confirm">[to confirm]</span> numbered, with a certificate pressed with the seal.</p>
    <h2 class="mono h">care</h2><p class="mono">[care]</p>
    <h2 class="mono h">delivery and returns</h2><p class="mono">ships to europe and the uk. price includes vat and import duty. [delivery time] [returns]</p>
  </section>
</main>''', current='shop')

# collectible pages: who made what
for c in DATA['collectibles']:
    page(c_url(c), f'{c["no"]} {c["by"]}, neinainoi', f'''
<main class="pd">
  <section class="pd-gallery" aria-label="photographs">
    <div class="pd-main seal-frame"><img src="img/seal-ink.svg" alt=""></div>
    <div class="pd-more"><div class="ph mono">[the piece]</div><div class="ph mono">[on a body]</div><div class="ph mono">[the maker at work]</div></div>
  </section>
  <section class="pd-info">
    <p class="mono">{e(c["no"])}  drop {e(DROP["no"])}</p>
    <h1 class="huge long">{e(c["title"])}</h1>
    <p class="big by">by {e(c["by"])}</p>
    <p class="mono">{e(c["what"])}</p>
    <div class="pd-buy"><span class="price">{e(c["price"])}</span><button class="btn" data-add="{e(c["no"])} {e(c["title"])}">add to bag</button></div>
    <p class="mono">{e(c["edition"])}. {e(c["left"])}.</p>
    <h2 class="mono h">who made it</h2><p class="mono">[the maker, in their words]</p>
    <h2 class="mono h">how it fits the snap</h2><p class="mono">[which parts it joins]</p>
    <h2 class="mono h">delivery and returns</h2><p class="mono">ships to europe and the uk. [delivery time] [returns]</p>
  </section>
</main>''', cls='acid', current='collectibles')

# shop
page('shop.html', 'shop, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">shop</h1>
  <div class="looks" style="margin-top:40px">{"".join(look_card(l) for l in L)}</div>
</section>
<section class="sec" id="kits">
  <h2 class="big">kits</h2><p class="mono" style="margin:8px 0 28px">drawings are suggestions. build your own.</p>
  <div class="kitpick">
    <div class="sizes" role="group" aria-label="kit size">{"".join(f'<button class="size" data-size="{k["size"]}" aria-pressed="{"true" if k["size"] == "m" else "false"}">{k["size"]}</button>' for k in K)}</div>
    <div>{"".join(f"""<div class="detail" id="kit-{k['size']}" data-kit="{k['size']}" {'' if k['size'] == 'm' else 'hidden'}>
      <div class="drawing" style="outline:var(--line);outline-offset:-1.5px;display:grid;place-items:center;aspect-ratio:1">{drawing(k['becomes'][1][1])}</div>
      <div style="display:flex;flex-direction:column;gap:14px">
        <p class="huge long">{SIZE_WORD[k['size']]}</p>
        <p class="mono">{e(k['says'].split('. ', 1)[1])}</p>
        <ul class="kc-parts">{''.join(f'<li>{glyph(p, "glyph sm")}<span>{p}</span><span class="n">[_]</span></li>' for p in GLYPH)}</ul>
        <p class="mono">kit {k['size']}  {e(k['price'])}</p>
        <button class="btn" data-add="kit {k['size']}">add kit {k['size']} to bag</button>
      </div></div>""" for k in K)}</div>
  </div>
</section>
</main>''', cls='acid', current='shop')

# collectibles: each one a product, credited to whoever made it
page('collectibles.html', 'collectibles, neinainoi', f'''
<main>
<section class="sec drop-sec" style="padding-top:40px">
  <div class="drop-num"><span class="mono">drop</span><span class="num-huge">{e(DROP["no"])}</span><span class="mono">{e(DROP["date"])}</span></div>
  <div><h1 class="huge long">collectibles</h1><p class="mono" style="margin:12px 0 32px">made by others, for the snap. numbered. few of each.</p>
  <div class="collabs full">{"".join(collectible(c) for c in DATA["collectibles"])}{YOU}</div></div>
</section>
</main>''', cls='acid', current='collectibles')

def way_card(w, say):
    anchor = e(w).replace(' ', '-')
    return (f'<figure id="{anchor}"><div class="frame mono"><span>[photo: <b data-wl>{e(L[0]["name"])}</b>, {e(w)}]</span></div>'
            f'<figcaption><span class="big">{e(w)}</span><span class="mono">{e(say)}</span></figcaption></figure>')


WAYGRID = ''.join(way_card(w, say) for w, say in DATA['ways'])

# worlds: people are different. one look, worn their way
page('worlds.html', 'worlds, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge q">which one are you?</h1>{cjk("which")}
  <p class="lead">one look. worn by everyone differently. over your clothes or on skin, bold or covered, for fun or after dark.</p>
  <div class="chips" role="group" aria-label="look" style="margin:24px 0">{"".join(f'<button class="chip" data-waylook="{e(l["name"])}" aria-pressed="{"true" if i == 0 else "false"}">no. {l["no"]} {l["name"]}</button>' for i, l in enumerate(L))}</div>
  <div class="waygrid">{WAYGRID}</div>
</section>
</main>''', current='worlds')

# the wall
page('wall.html', 'the wall, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">the wall</h1>
  <p class="mono" style="margin:12px 0 28px">made by you. numbered by us. tag @nei.nai.noi or post on [xiaohongshu]. we choose what goes up.</p>
  <div class="challenge wide"><span class="mono">this week</span><p class="big">{e(CH["title"])}</p><span class="mono">{e(CH["tag"])}  until {e(CH["until"])}</span></div>
  <div class="chips" role="group" aria-label="filter" style="margin:28px 0"><button class="chip" data-filter="all" aria-pressed="true">all</button>{"".join(f'<button class="chip" data-filter="{w}" aria-pressed="false">{w}</button>' for w, _ in W)}</div>
  <div class="wall big">{"".join(wall_item(x, True) for x in DATA["wall"])}</div>
</section>
</main>''', cls='cobalt', current='the wall')

# build: the field
page('build.html', 'build, neinainoi', f'''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">build</h1>{cjk("build")}
  <p class="mono" style="margin:12px 0 28px">three parts. no rules. every build has a code: send it, post it, wear it.</p>
  {field(start=HARNESS)}
</section>
</main>''', current='build', field=True)

# bag
page('bag.html', 'bag, neinainoi', '''
<main>
<section class="sec" style="padding-top:40px">
  <h1 class="huge">bag</h1>
  <ul class="lines" data-lines style="margin-top:32px"><li><span>empty.</span></li></ul>
  <div style="display:flex;gap:12px;margin-top:24px;flex-wrap:wrap"><button class="btn" disabled>checkout opens at launch</button><button class="btn ghost" data-clear>empty the bag</button></div>
  <p class="mono" style="margin-top:16px;color:var(--grey)">prices include vat and import duty. shipping is added at checkout. europe and the uk.</p>
</section>
</main>''', current='bag')

# index: plain text, every state one click away, no javascript needed
page('all.html', 'index, neinainoi', f'''
<main class="plain">
  <h1 class="big">index</h1>
  <h2>looks</h2><ul>{"".join(f'<li><a href="{look_url(l)}">no. {l["no"]} {e(l["name"])}</a><span>{e(l["price"])}</span></li>' for l in L)}</ul>
  <h2>kits</h2><ul>{"".join(f'<li><a href="shop.html#kit-{k["size"]}">kit {k["size"]}, {SIZE_WORD[k["size"]]}</a><span>{e(k["parts"])}  {e(k["price"])}</span></li>' for k in K)}</ul>
  <h2>collectibles</h2><ul>{"".join(f'<li><a href="{c_url(c)}">{e(c["no"])} {e(c["title"])} by {e(c["by"])}</a><span>{e(c["price"])}</span></li>' for c in DATA["collectibles"])}<li><a href="mailto:hello@neinainoi.com">make one with us</a></li></ul>
  <h2>pages</h2><ul><li><a href="index.html">home</a></li><li><a href="shop.html">shop</a></li><li><a href="collectibles.html">collectibles</a></li><li><a href="worlds.html">worlds</a></li><li><a href="wall.html">the wall</a></li><li><a href="build.html">build</a></li><li><a href="bag.html">bag</a></li></ul>
  <h2 id="shipping">shipping</h2><ul><li><span>europe and the uk. prices include vat and import duty. shipping is added at checkout.</span></li><li><span>[times and costs]</span></li></ul>
  <h2>contact</h2><ul><li><a href="mailto:hello@neinainoi.com">hello@neinainoi.com</a></li><li><a href="https://www.instagram.com/nei.nai.noi/">instagram @nei.nai.noi</a></li><li id="xiaohongshu"><span>xiaohongshu [account to come]</span></li></ul>
  <h2 id="legal">legal</h2><ul><li><span>[legal notice, from the founder]</span></li></ul>
</main>''')

print('written:', sorted(p.name for p in HERE.glob('*.html')))
