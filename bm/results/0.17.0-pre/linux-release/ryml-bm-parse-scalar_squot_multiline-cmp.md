## parse benchmark: scalar_squot_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_squot_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_squot_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_squot_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_squot_multiline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_squot_multiline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_squot_multiline: MB/s](./ryml-bm-parse-scalar_squot_multiline-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_squot_multiline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_squot_multiline: CPU time](./ryml-bm-parse-scalar_squot_multiline-cmp-cpu_time_ms.png)](./ryml-bm-parse-scalar_squot_multiline-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                            parse benchmark: scalar_squot_multiline                             |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  374.51 |  13.36x | 1236.25% |          0.19 |       0.07x |     -92.52% |
| ryml.ievt_noresize  |  379.19 |  13.53x | 1252.93% |          0.19 |       0.07x |     -92.61% |
| ryml.tree           |  386.17 |  13.78x | 1277.85% |          0.19 |       0.07x |     -92.74% |
| libyaml_arena       |  144.47 |   5.15x |  415.47% |          0.50 |       0.19x |     -80.60% |
| libyaml_arena_reuse |  145.11 |   5.18x |  417.74% |          0.50 |       0.19x |     -80.69% |
| libfyaml_arena      |  166.20 |   5.93x |  493.00% |          0.43 |       0.17x |     -83.14% |
| yamlcpp_arena       |   28.03 |   1.00x |    0.00% |          2.58 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

