## parse benchmark: blueprints

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-blueprints-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-blueprints-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: blueprints

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-blueprints-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-blueprints-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-blueprints: MB/s](./ryml-bm-parse-blueprints-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-blueprints-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-blueprints: CPU time](./ryml-bm-parse-blueprints-cmp-cpu_time_ms.png)](./ryml-bm-parse-blueprints-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: blueprints                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  199.73 |  26.90x | 2589.58% |         26.27 |       0.04x |     -96.28% |
| ryml.ievt_noresize  |  212.57 |  28.62x | 2762.46% |         24.68 |       0.03x |     -96.51% |
| ryml.tree           |  194.50 |  26.19x | 2519.06% |         26.97 |       0.04x |     -96.18% |
| libyaml_arena       |   55.59 |   7.49x |  648.63% |         94.37 |       0.13x |     -86.64% |
| libyaml_arena_reuse |   67.56 |   9.10x |  809.73% |         77.66 |       0.11x |     -89.01% |
| libfyaml_arena      |    5.00 |   0.67x |  -32.63% |       1048.62 |       1.48x |      48.43% |
| yamlcpp_arena       |    7.43 |   1.00x |    0.00% |        706.46 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

