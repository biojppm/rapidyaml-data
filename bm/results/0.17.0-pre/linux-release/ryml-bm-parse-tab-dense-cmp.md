## parse benchmark: tab-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-tab-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-tab-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: tab-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-tab-dense-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-tab-dense-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-tab-dense: MB/s](./ryml-bm-parse-tab-dense-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-tab-dense-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-tab-dense: CPU time](./ryml-bm-parse-tab-dense-cmp-cpu_time_ms.png)](./ryml-bm-parse-tab-dense-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: tab-dense                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  244.53 |  14.86x | 1386.35% |          2.97 |       0.07x |     -93.27% |
| ryml.ievt_noresize  |  231.51 |  14.07x | 1307.16% |          3.14 |       0.07x |     -92.89% |
| ryml.tree           |  254.04 |  15.44x | 1444.16% |          2.86 |       0.06x |     -93.52% |
| libyaml_arena       |  106.75 |   6.49x |  548.85% |          6.81 |       0.15x |     -84.59% |
| libyaml_arena_reuse |  107.65 |   6.54x |  554.36% |          6.75 |       0.15x |     -84.72% |
| libfyaml_arena      |    0.55 |   0.03x |  -96.64% |       1314.07 |      29.74x |    2874.18% |
| yamlcpp_arena       |   16.45 |   1.00x |    0.00% |         44.18 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

