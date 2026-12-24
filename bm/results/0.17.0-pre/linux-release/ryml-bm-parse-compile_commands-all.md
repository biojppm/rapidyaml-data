## parse benchmark: compile_commands

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-compile_commands-ryml_tree_estimate'>ryml_tree_estimate</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-compile_commands-ryml_tree_estimate"/>

### parse benchmark: compile_commands

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-compile_commands-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-compile_commands-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-compile_commands: MB/s](./ryml-bm-parse-compile_commands-all-mega_bytes_per_second.png)](./ryml-bm-parse-compile_commands-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-compile_commands: CPU time](./ryml-bm-parse-compile_commands-all-cpu_time_ms.png)](./ryml-bm-parse-compile_commands-all-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------------------------------------+
|                                              parse benchmark: compile_commands                                               |
+--------------------------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_tree_estimate                               | 5224.05 | 240.86x | 23986.11% |          0.01 |       0.00x |     -99.58% |
| ryml_ievt_estimate                               |  560.86 |  25.86x |  2485.92% |          0.08 |       0.04x |     -96.13% |
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  816.42 |  37.64x |  3664.20% |          0.06 |       0.03x |     -97.34% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  420.44 |  19.38x |  1838.50% |          0.11 |       0.05x |     -94.84% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  819.02 |  37.76x |  3676.19% |          0.06 |       0.03x |     -97.35% |
| ryml_yaml_ievt_resize_inplace_reuse              |  822.91 |  37.94x |  3694.11% |          0.06 |       0.03x |     -97.36% |
| ryml_yaml_ievt_resize_inplace_reserve            |  822.02 |  37.90x |  3690.04% |          0.06 |       0.03x |     -97.36% |
| ryml_yaml_ievt_resize_inplace                    |  413.33 |  19.06x |  1805.69% |          0.11 |       0.05x |     -94.75% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  740.18 |  34.13x |  3312.67% |          0.06 |       0.03x |     -97.07% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  246.18 |  11.35x |  1035.05% |          0.19 |       0.09x |     -91.19% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  724.38 |  33.40x |  3239.82% |          0.06 |       0.03x |     -97.01% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  734.82 |  33.88x |  3287.99% |          0.06 |       0.03x |     -97.05% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  737.54 |  34.01x |  3300.50% |          0.06 |       0.03x |     -97.06% |
| ryml_yaml_ievt_noresize_inplace                  |  362.83 |  16.73x |  1572.89% |          0.13 |       0.06x |     -94.02% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  681.65 |  31.43x |  3042.85% |          0.07 |       0.03x |     -96.82% |
| ryml_yaml_tree_inplace_nofilter                  |  688.29 |  31.73x |  3073.43% |          0.07 |       0.03x |     -96.85% |
| ryml_yaml_tree_inplace_reuse_reserve             |  709.46 |  32.71x |  3171.07% |          0.07 |       0.03x |     -96.94% |
| ryml_yaml_tree_inplace_reuse                     |  698.92 |  32.22x |  3122.44% |          0.07 |       0.03x |     -96.90% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  701.28 |  32.33x |  3133.35% |          0.07 |       0.03x |     -96.91% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  682.78 |  31.48x |  3048.03% |          0.07 |       0.03x |     -96.82% |
| ryml_yaml_tree_inplace_reserve                   |  706.78 |  32.59x |  3158.71% |          0.07 |       0.03x |     -96.93% |
| ryml_yaml_tree_inplace                           |  690.00 |  31.81x |  3081.33% |          0.07 |       0.03x |     -96.86% |
| ryml_yaml_tree_arena_nofilter_reserve            |  703.47 |  32.43x |  3143.44% |          0.07 |       0.03x |     -96.92% |
| ryml_yaml_tree_arena_nofilter                    |  683.49 |  31.51x |  3051.31% |          0.07 |       0.03x |     -96.83% |
| ryml_yaml_tree_arena_reuse_reserve               |  679.45 |  31.33x |  3032.67% |          0.07 |       0.03x |     -96.81% |
| ryml_yaml_tree_arena_reuse                       |  695.68 |  32.08x |  3107.54% |          0.07 |       0.03x |     -96.88% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  704.32 |  32.47x |  3147.35% |          0.07 |       0.03x |     -96.92% |
| ryml_yaml_tree_arena_reuse_nofilter              |  681.56 |  31.42x |  3042.40% |          0.07 |       0.03x |     -96.82% |
| ryml_yaml_tree_arena_reserve                     |  700.80 |  32.31x |  3131.12% |          0.07 |       0.03x |     -96.91% |
| ryml_yaml_tree_arena                             |  683.15 |  31.50x |  3049.73% |          0.07 |       0.03x |     -96.83% |
| ryml_json_ievt_resize_inplace_nofilter_reserve   |  874.18 |  40.31x |  3930.53% |          0.05 |       0.02x |     -97.52% |
| ryml_json_ievt_resize_inplace_nofilter           |  449.31 |  20.72x |  1971.60% |          0.10 |       0.05x |     -95.17% |
| ryml_json_ievt_resize_inplace_reuse_nofilter     |  865.13 |  39.89x |  3888.77% |          0.05 |       0.03x |     -97.49% |
| ryml_json_ievt_resize_inplace_reuse              |  870.96 |  40.16x |  3915.66% |          0.05 |       0.02x |     -97.51% |
| ryml_json_ievt_resize_inplace_reserve            |  871.94 |  40.20x |  3920.18% |          0.05 |       0.02x |     -97.51% |
| ryml_json_ievt_resize_inplace                    |  449.28 |  20.71x |  1971.45% |          0.10 |       0.05x |     -95.17% |
| ryml_json_ievt_noresize_inplace_nofilter_reserve |  771.65 |  35.58x |  3457.81% |          0.06 |       0.03x |     -97.19% |
| ryml_json_ievt_noresize_inplace_nofilter         |  386.44 |  17.82x |  1681.73% |          0.12 |       0.06x |     -94.39% |
| ryml_json_ievt_noresize_inplace_reuse_nofilter   |  772.38 |  35.61x |  3461.17% |          0.06 |       0.03x |     -97.19% |
| ryml_json_ievt_noresize_inplace_reuse            |  771.44 |  35.57x |  3456.83% |          0.06 |       0.03x |     -97.19% |
| ryml_json_ievt_noresize_inplace_reserve          |  771.47 |  35.57x |  3456.93% |          0.06 |       0.03x |     -97.19% |
| ryml_json_ievt_noresize_inplace                  |  385.23 |  17.76x |  1676.15% |          0.12 |       0.06x |     -94.37% |
| ryml_json_tree_inplace_nofilter_reserve          |  735.71 |  33.92x |  3292.10% |          0.06 |       0.03x |     -97.05% |
| ryml_json_tree_inplace_nofilter                  |  716.91 |  33.05x |  3205.42% |          0.07 |       0.03x |     -96.97% |
| ryml_json_tree_inplace_reuse_reserve             |  741.28 |  34.18x |  3317.74% |          0.06 |       0.03x |     -97.07% |
| ryml_json_tree_inplace_reuse                     |  740.74 |  34.15x |  3315.26% |          0.06 |       0.03x |     -97.07% |
| ryml_json_tree_inplace_reuse_nofilter_reserve    |  742.55 |  34.24x |  3323.61% |          0.06 |       0.03x |     -97.08% |
| ryml_json_tree_inplace_reuse_nofilter            |  742.74 |  34.25x |  3324.51% |          0.06 |       0.03x |     -97.08% |
| ryml_json_tree_inplace_reserve                   |  740.53 |  34.14x |  3314.31% |          0.06 |       0.03x |     -97.07% |
| ryml_json_tree_inplace                           |  714.43 |  32.94x |  3193.98% |          0.07 |       0.03x |     -96.96% |
| ryml_json_tree_arena_nofilter_reserve            |  732.20 |  33.76x |  3275.88% |          0.06 |       0.03x |     -97.04% |
| ryml_json_tree_arena_nofilter                    |  707.08 |  32.60x |  3160.06% |          0.07 |       0.03x |     -96.93% |
| ryml_json_tree_arena_reuse_reserve               |  732.04 |  33.75x |  3275.17% |          0.06 |       0.03x |     -97.04% |
| ryml_json_tree_arena_reuse                       |  730.00 |  33.66x |  3265.77% |          0.06 |       0.03x |     -97.03% |
| ryml_json_tree_arena_reuse_nofilter_reserve      |  732.98 |  33.80x |  3279.51% |          0.06 |       0.03x |     -97.04% |
| ryml_json_tree_arena_reuse_nofilter              |  729.92 |  33.65x |  3265.37% |          0.06 |       0.03x |     -97.03% |
| ryml_json_tree_arena_reserve                     |  728.79 |  33.60x |  3260.18% |          0.06 |       0.03x |     -97.02% |
| ryml_json_tree_arena                             |  705.17 |  32.51x |  3151.27% |          0.07 |       0.03x |     -96.92% |
| libyaml_arena                                    |  132.48 |   6.11x |   510.81% |          0.35 |       0.16x |     -83.63% |
| libyaml_arena_reuse                              |  134.25 |   6.19x |   518.98% |          0.35 |       0.16x |     -83.84% |
| libfyaml_arena                                   |  142.78 |   6.58x |   558.32% |          0.33 |       0.15x |     -84.81% |
| yamlcpp_arena                                    |   21.69 |   1.00x |     0.00% |          2.16 |       1.00x |       0.00% |
| rapidjson_arena                                  |  744.70 |  34.34x |  3333.52% |          0.06 |       0.03x |     -97.09% |
| rapidjson_inplace                                | 1706.78 |  78.69x |  7769.32% |          0.03 |       0.01x |     -98.73% |
| sajson_arena                                     |  583.63 |  26.91x |  2590.91% |          0.08 |       0.04x |     -96.28% |
| sajson_inplace                                   |  588.59 |  27.14x |  2613.76% |          0.08 |       0.04x |     -96.32% |
| jsoncpp_arena                                    |  297.46 |  13.71x |  1271.50% |          0.16 |       0.07x |     -92.71% |
| nlohmann_arena                                   |  188.15 |   8.67x |   767.48% |          0.25 |       0.12x |     -88.47% |
+--------------------------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

