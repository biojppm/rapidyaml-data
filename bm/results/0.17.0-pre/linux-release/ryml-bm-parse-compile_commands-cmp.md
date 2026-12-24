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
  * [MB/s](./ryml-bm-parse-compile_commands-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-compile_commands-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-compile_commands: MB/s](./ryml-bm-parse-compile_commands-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-compile_commands-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-compile_commands: CPU time](./ryml-bm-parse-compile_commands-cmp-cpu_time_ms.png)](./ryml-bm-parse-compile_commands-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                               parse benchmark: compile_commands                                |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  822.91 |  37.94x | 3694.11% |          0.06 |       0.03x |     -97.36% |
| ryml.ievt_noresize  |  734.82 |  33.88x | 3287.99% |          0.06 |       0.03x |     -97.05% |
| ryml.tree           |  709.46 |  32.71x | 3171.07% |          0.07 |       0.03x |     -96.94% |
| libyaml_arena       |  132.48 |   6.11x |  510.81% |          0.35 |       0.16x |     -83.63% |
| libyaml_arena_reuse |  134.25 |   6.19x |  518.98% |          0.35 |       0.16x |     -83.84% |
| libfyaml_arena      |  142.78 |   6.58x |  558.32% |          0.33 |       0.15x |     -84.81% |
| yamlcpp_arena       |   21.69 |   1.00x |    0.00% |          2.16 |       1.00x |       0.00% |
| rapidjson_arena     |  744.70 |  34.34x | 3333.52% |          0.06 |       0.03x |     -97.09% |
| rapidjson_inplace   | 1706.78 |  78.69x | 7769.32% |          0.03 |       0.01x |     -98.73% |
| sajson_arena        |  583.63 |  26.91x | 2590.91% |          0.08 |       0.04x |     -96.28% |
| sajson_inplace      |  588.59 |  27.14x | 2613.76% |          0.08 |       0.04x |     -96.32% |
| jsoncpp_arena       |  297.46 |  13.71x | 1271.50% |          0.16 |       0.07x |     -92.71% |
| nlohmann_arena      |  188.15 |   8.67x |  767.48% |          0.25 |       0.12x |     -88.47% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

