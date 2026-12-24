## parse benchmark: dq-tsv-some

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-tsv-some-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-tsv-some-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-tsv-some

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-tsv-some-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-tsv-some-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-tsv-some: MB/s](./ryml-bm-parse-dq-tsv-some-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-dq-tsv-some-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-tsv-some: CPU time](./ryml-bm-parse-dq-tsv-some-cmp-cpu_time_ms.png)](./ryml-bm-parse-dq-tsv-some-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: dq-tsv-some                                  |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  192.74 |   7.65x |  664.83% |         13.68 |       0.13x |     -86.93% |
| ryml.ievt_noresize  |  190.97 |   7.58x |  657.80% |         13.81 |       0.13x |     -86.80% |
| ryml.tree           |  208.35 |   8.27x |  726.81% |         12.66 |       0.12x |     -87.91% |
| libyaml_arena       |  158.96 |   6.31x |  530.81% |         16.59 |       0.16x |     -84.15% |
| libyaml_arena_reuse |  158.77 |   6.30x |  530.03% |         16.61 |       0.16x |     -84.13% |
| libfyaml_arena      |  145.05 |   5.76x |  475.60% |         18.18 |       0.17x |     -82.63% |
| yamlcpp_arena       |   25.20 |   1.00x |    0.00% |        104.64 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

